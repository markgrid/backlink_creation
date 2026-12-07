/**
 * Browser tools for the Cursor signup agent. Same actions as the Claude driver.
 * Chrome / Bright Data must already be reachable via CDP_URL. Spawned as an MCP stdio server.
 *
 *   CDP_URL=http://127.0.0.1:9400 OUT_DIR=/path node src/browser-mcp.mjs
 *   CDP_URL=wss://USER:PASS@brd.superproxy.io:9222 OUT_DIR=/path node src/browser-mcp.mjs
 */
import fs from "node:fs";
import path from "node:path";
import { McpServer } from "@modelcontextprotocol/sdk/server/mcp.js";
import { StdioServerTransport } from "@modelcontextprotocol/sdk/server/stdio.js";
import { chromium } from "playwright-core";
import { z } from "zod";
import { actionTimeoutMs, connectOverCdp, isDisconnectError, navTimeoutMs, resolveCdp } from "./brightdata.mjs";

const cdp = resolveCdp(process.env.CDP_URL || "");
const outDir = process.env.OUT_DIR || "";
const NAV_MS = navTimeoutMs();
const ACT_MS = actionTimeoutMs();
let page;
let browser;
let ctx;

async function bindBrowser(b) {
  browser = b;
  browser.on("disconnected", () => {
    browser = undefined;
    ctx = undefined;
    page = undefined;
  });
  ctx = browser.contexts()[0] || (await browser.newContext());
  ctx.on("page", (p) => {
    page = p;
    p.waitForLoadState("domcontentloaded").catch(() => {});
  });
}

async function getPage() {
  try {
    if (!browser || !browser.isConnected()) {
      await bindBrowser(await connectOverCdp(chromium, cdp));
    }
    if (!ctx) {
      ctx = browser.contexts()[0] || (await browser.newContext());
    }
    if (page && !page.isClosed()) return page;
    const open = ctx.pages().filter((p) => !p.isClosed());
    page = open[open.length - 1] || (await ctx.newPage());
    return page;
  } catch (err) {
    if (!isDisconnectError(err)) throw err;
    browser = undefined;
    ctx = undefined;
    page = undefined;
    await bindBrowser(await connectOverCdp(chromium, cdp));
    page = await ctx.newPage();
    return page;
  }
}

function clip(s, n = 12000) {
  s = String(s || "");
  return s.length > n ? s.slice(0, n) + "\n…[truncated]" : s;
}

let lastBody = "";

function oneLine(s, n = 160) {
  return String(s || "").split("\n")[0].replace(/\s+/g, " ").trim().slice(0, n);
}

function isGmailList(url) {
  if (!/mail\.google\.com/i.test(url || "")) return false;
  const hash = (url.split("#")[1] || "").split("?")[0];
  if (!hash) return true;
  const last = hash.split("/").filter(Boolean).pop() || "";
  return !(last.length >= 16 && /^[A-Za-z0-9_-]+$/.test(last));
}

const KEEP_LONG = /https?:\/\/|\bsaved\b|\bpublished\b|\blive\b|\bverify\b|\bcode\b|\bconfirm/i;
const GMAIL_CHROME = /^(inbox|starred|snoozed|sent|drafts|purchases|more|compose|labels|search|primary|promotions|social|updates|forums|important|spam|trash|skip to content|using gmail with screen readers|try gemini|upgrade|conversations|none selected)$/i;

function collapseLongLists(lines) {
  const out = [];
  let i = 0;
  while (i < lines.length) {
    let j = i;
    while (j < lines.length && lines[j].length > 0 && lines[j].length <= 40) j++;
    if (j - i >= 25) {
      out.push(...lines.slice(i, i + 15));
      const rest = lines.slice(i + 15, j);
      if (rest.length) out.push(`[list of ${rest.length} more short lines, first: ${rest.slice(0, 3).join(", ")}]`);
      i = j;
    } else {
      out.push(lines[i]);
      i++;
    }
  }
  return out;
}

function trimBody(url, body) {
  if (isGmailList(url)) {
    const subjects = body.split("\n").map((s) => s.trim()).filter((s) => {
      return s.length >= 20 && s.length <= 110 && !GMAIL_CHROME.test(s);
    }).slice(0, 15);
    return `Inbox subjects:\n${subjects.join("\n")}`;
  }
  if (/mail\.google\.com/i.test(url || "")) {
    const lines = body.split("\n").map((s) => s.trim()).filter(Boolean);
    const important = lines.filter((s) => KEEP_LONG.test(s)).slice(0, 8);
    return clip([...important, ...lines.slice(-80)].join("\n"), 4000);
  }
  let lines = body.split("\n").map((s) => s.trim()).filter((s) => s && (s.length <= 120 || KEEP_LONG.test(s)));
  lines = collapseLongLists(lines);
  if (lines.length > 70) lines = [...lines.slice(0, 40), "…", ...lines.slice(-20)];
  let text = lines.join("\n");
  if (text.length > 1800) {
    const tail = lines.slice(-12).join("\n");
    text = `${text.slice(0, 1400)}\n…\n${tail}`;
    if (text.length > 2200) text = text.slice(0, 2200);
  }
  return text;
}

function pageText(url, title, body, issue, note) {
  const header = `url: ${url}\ntitle: ${title}`;
  const reason = issue ? `Action failed: ${oneLine(issue)}\n` : "";
  const norm = body.trim();
  const same = norm === lastBody && norm.length > 80;
  if (norm) lastBody = norm;
  if (same) return `${reason}${note ? `${note}\n` : ""}${header}\n\npage unchanged`;
  return `${reason}${header}\n\n${trimBody(url, body)}`;
}

const ISSUE = /verify you are human|are you a robot|sorry, you have been blocked|just a moment|security check|unusual traffic|something went wrong|access denied|captcha/i;

async function look(issue, note) {
  const p = await getPage();
  let body = "";
  let title = "";
  try {
    body = await p.locator("body").innerText({ timeout: ACT_MS });
    title = await p.title();
  } catch (err) {
    issue = issue || err.message || "the page did not load";
  }
  if (!issue && body.trim().length < 40) issue = "the page has almost no text";
  if (!issue && ISSUE.test(body)) issue = "the page is showing a check or an error";
  const text = pageText(p.url(), title, body, issue, note);
  if (!issue) return { content: [{ type: "text", text }] };
  const content = [{ type: "text", text: `Screenshot included.\n${text}` }];
  try {
    const shot = await p.screenshot({ type: "jpeg", quality: 55 });
    content.push({ type: "image", data: shot.toString("base64"), mimeType: "image/jpeg" });
  } catch (err) {
    content[0].text += `\nScreenshot failed: ${oneLine(err.message)}`;
  }
  return { content };
}

async function step(fn, note) {
  try {
    await fn();
    return look(undefined, note);
  } catch (err) {
    return look(err.message || "the action failed", note);
  }
}

function fail(text) {
  return { content: [{ type: "text", text }], isError: true };
}

const server = new McpServer({ name: "offpage-browser", version: "1.0.0" });

server.registerTool("browser_look", {
  description: "Read the current page: URL and visible text. A screenshot is included only when the page shows a check or an error.",
  inputSchema: {},
}, async () => look());

server.registerTool("browser_goto", {
  description: "Open a URL in the current tab. A screenshot is included only if the load fails or the page shows a check or an error.",
  inputSchema: { url: z.string() },
}, async ({ url }) => step(async () => {
  const p = await getPage();
  await p.goto(url, { waitUntil: "domcontentloaded", timeout: NAV_MS });
}));

server.registerTool("browser_click", {
  description: "Click something visible. A screenshot is included only if the click fails or the page shows a check or an error.",
  inputSchema: { text: z.string().optional(), selector: z.string().optional() },
}, async ({ text, selector }) => step(async () => {
  const p = await getPage();
  if (selector) await p.locator(selector).first().click({ timeout: ACT_MS });
  else if (text) await p.getByText(text, { exact: false }).first().click({ timeout: ACT_MS });
  else throw new Error("pass text or selector");
  await p.waitForTimeout(1500);
}));

server.registerTool("browser_click_xy", {
  description: "Click at a point from the last screenshot. Use it only after a screenshot was included.",
  inputSchema: { x: z.number(), y: z.number() },
}, async ({ x, y }) => step(async () => {
  const p = await getPage();
  await p.mouse.click(x, y);
  await p.waitForTimeout(1500);
}));

server.registerTool("browser_type", {
  description: "Type into a field. A screenshot is included only if typing fails or the page shows a check or an error.",
  inputSchema: { text: z.string(), label: z.string().optional(), selector: z.string().optional() },
}, async ({ text, label, selector }) => step(async () => {
  const p = await getPage();
  const loc = selector
    ? p.locator(selector).first()
    : label
      ? p.getByLabel(label, { exact: false }).first()
      : p.locator(":focus");
  await loc.click({ timeout: ACT_MS });
  await loc.fill(text);
}, label
  ? `Typed into "${label}". Field values are not shown in the page text.`
  : "Typed into the field. Field values are not shown in the page text."));

server.registerTool("browser_press", {
  description: "Press a keyboard key, for example Enter or Escape.",
  inputSchema: { key: z.string() },
}, async ({ key }) => step(async () => {
  const p = await getPage();
  await p.keyboard.press(key);
  await p.waitForTimeout(400);
}));

server.registerTool("browser_upload", {
  description: "Attach a local file to the first file input, or to a CSS selector.",
  inputSchema: { path: z.string(), selector: z.string().optional() },
}, async ({ path: file, selector }) => step(async () => {
  const p = await getPage();
  const loc = p.locator(selector || "input[type=file]").first();
  await loc.setInputFiles(file);
}));

server.registerTool("browser_finish", {
  description: "End the run. status is done, blocked_challenge, blocked_phone, blocked_paid, blocked_other, or failed.",
  inputSchema: {
    status: z.string(),
    profile_url: z.string().optional(),
    username: z.string().optional(),
    link_added: z.boolean().optional(),
    reason: z.string(),
  },
}, async (result) => {
  if (!outDir) return fail("OUT_DIR is not set");
  fs.mkdirSync(outDir, { recursive: true });
  fs.writeFileSync(path.join(outDir, "cursor-result.json"), JSON.stringify(result, null, 2));
  return { content: [{ type: "text", text: "recorded" }] };
});

const transport = new StdioServerTransport();
await server.connect(transport);
