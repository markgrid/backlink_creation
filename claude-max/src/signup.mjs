/**
 * One platform signup using Claude Max (Claude Code login) and Chrome over CDP.
 * Chrome must already be listening (./claude-signup.sh starts it).
 *
 *   node src/signup.mjs --task /app/out/signup/.../task.txt --cdp http://127.0.0.1:9229 --out <rundir>
 */
import fs from "node:fs";
import path from "node:path";
import { createSdkMcpServer, query, tool } from "@anthropic-ai/claude-agent-sdk";
import { chromium } from "playwright-core";
import { z } from "zod";
import { actionTimeoutMs, connectOverCdp, isDisconnectError, navTimeoutMs, resolveCdp } from "./brightdata.mjs";

const SYSTEM = `You set up a real company's public profile on a third-party website so their official link is on the page.
Use only the browser tools. The Chrome window is already signed in to the client's Google account.
Work through every step the site shows until the account, profile and website link are done.
Do not skip a site because the brand "does not fit" the niche — still create the free account and put the website link on a public page.
Stay on the free plan. Never type a card number. Do not change the Google account.
If the task includes the Google account password and Google asks for it, type that password and continue. Do not stop because a password field appeared.
After each action you get the page URL and a shortened copy of the visible text. The same page comes back as "page unchanged". A typed field does not show its value there. Long option lists are collapsed to the first few entries. An inbox shows subject lines, and an opened mail shows that mail. A failed action is one line plus the page. A screenshot is included only when that action fails or the page is showing a check or an error. Use the text to choose the next click.
If a step does not go through, wait for the page to finish loading and try again. Call browser_finish with blocked_challenge only after several real tries still leave the page unfinished, and say what the page showed.
When you are finished, call browser_finish with status done, the public URL, the username, whether the link is visible, and a reason that includes a short numbered recipe: the clicks and fills you used, with brand-specific text replaced by placeholders like {brand.name}, {brand.url}, {brand.email}, {brand.bio}. That recipe must be reusable for another brand.
If you cannot finish for another reason (phone required, paid plan, site error), call browser_finish with blocked_phone, blocked_paid, blocked_other or failed, and still include in the reason what you tried (numbered steps) and what the page showed.`;

function arg(name, fallback = "") {
  const i = process.argv.indexOf(name);
  return i >= 0 && process.argv[i + 1] ? process.argv[i + 1] : fallback;
}

const taskPath = arg("--task");
const cdp = resolveCdp(arg("--cdp", ""));
const outDir = arg("--out");
const model = process.env.OFFPAGE_CLAUDE_MODEL || "claude-sonnet-5-5";
const effort = process.env.OFFPAGE_CLAUDE_EFFORT || "medium";
const NAV_MS = navTimeoutMs();
const ACT_MS = actionTimeoutMs();
if (!taskPath || !outDir) {
  console.error("usage: node src/signup.mjs --task <task.txt> --out <rundir> [--cdp URL]");
  process.exit(2);
}

const task = fs.readFileSync(taskPath, "utf8");
const notePath = path.join(outDir, "script-note.txt");
const note = fs.existsSync(notePath) ? fs.readFileSync(notePath, "utf8").trim() : "";
const prompt = note
  ? `The script already did the ordinary steps. Do not repeat a step that worked. Finish the page, or stop if it is blocked.\n\n${note}\n\nTASK:\n${task}`
  : task;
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
  // Follow popups (e.g. "Sign in with Google" windows): the newest open tab is the one the tools act on.
  ctx.on("page", (p) => { page = p; p.waitForLoadState("domcontentloaded").catch(() => {}); });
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
    page = open[open.length - 1] || (await ctx.newPage());   // popup closed: back to the last remaining tab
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
    // A form is a short run of labels. A long run is an option list after those labels.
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
  if (!issue) {
    console.error("page-text", text.length);
    return { content: [{ type: "text", text }] };
  }
  console.error("page-shot", text.length);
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

const browser_look = tool(
  "browser_look",
  "Read the current page: URL and visible text. A screenshot is included only when the page shows a check or an error.",
  {},
  async () => look(),
);

const browser_goto = tool(
  "browser_goto",
  "Open a URL in the current tab. Returns the page text. A screenshot is included only if the load fails or the page shows a check or an error.",
  { url: z.string() },
  async ({ url }) => step(async () => {
    const p = await getPage();
    await p.goto(url, { waitUntil: "domcontentloaded", timeout: NAV_MS });
  }),
);

const browser_click = tool(
  "browser_click",
  "Click something visible. Pass the visible label (button or link text). Optional CSS selector instead. A screenshot is included only if the click fails or the page shows a check or an error.",
  { text: z.string().optional(), selector: z.string().optional() },
  async ({ text, selector }) => step(async () => {
    const p = await getPage();
    if (selector) await p.locator(selector).first().click({ timeout: ACT_MS });
    else if (text) await p.getByText(text, { exact: false }).first().click({ timeout: ACT_MS });
    else throw new Error("pass text or selector");
    await p.waitForTimeout(1500);
  }),
);

const browser_click_xy = tool(
  "browser_click_xy",
  "Click at a point from the last screenshot (x, y in screenshot pixels). Use it only after a screenshot was included, for a control the text click cannot reach.",
  { x: z.number(), y: z.number() },
  async ({ x, y }) => step(async () => {
    const p = await getPage();
    await p.mouse.click(x, y);
    await p.waitForTimeout(1500);
  }),
);

const browser_type = tool(
  "browser_type",
  "Type into the focused field, or into a field matching the label or CSS selector. Clears the field first. A screenshot is included only if the typing fails or the page shows a check or an error.",
  { text: z.string(), label: z.string().optional(), selector: z.string().optional() },
  async ({ text, label, selector }) => step(async () => {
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
    : "Typed into the field. Field values are not shown in the page text."),
);

const browser_press = tool(
  "browser_press",
  "Press a keyboard key, for example Enter or Escape.",
  { key: z.string() },
  async ({ key }) => step(async () => {
    const p = await getPage();
    await p.keyboard.press(key);
    await p.waitForTimeout(400);
  }),
);

const browser_upload = tool(
  "browser_upload",
  "Attach a local file to the first file input, or to a CSS selector.",
  { path: z.string(), selector: z.string().optional() },
  async ({ path: file, selector }) => step(async () => {
    const p = await getPage();
    const loc = p.locator(selector || "input[type=file]").first();
    await loc.setInputFiles(file);
  }),
);

const browser_finish = tool(
  "browser_finish",
  "End the run. status is done, blocked_challenge, blocked_phone, blocked_paid, blocked_other, or failed.",
  {
    status: z.string(),
    profile_url: z.string().optional(),
    username: z.string().optional(),
    link_added: z.boolean().optional(),
    reason: z.string(),
  },
  async (result) => {
    fs.writeFileSync(path.join(outDir, "claude-result.json"), JSON.stringify(result, null, 2));
    return { content: [{ type: "text", text: "recorded" }] };
  },
);

const mcp = createSdkMcpServer({
  name: "browser",
  version: "1.0.0",
  tools: [browser_look, browser_goto, browser_click, browser_click_xy, browser_type, browser_press, browser_upload, browser_finish],
});

const toolNames = [
  "mcp__browser__browser_look",
  "mcp__browser__browser_goto",
  "mcp__browser__browser_click",
  "mcp__browser__browser_click_xy",
  "mcp__browser__browser_type",
  "mcp__browser__browser_press",
  "mcp__browser__browser_upload",
  "mcp__browser__browser_finish",
];

const claudeDir = process.env.CLAUDE_CONFIG_DIR || path.resolve(process.cwd(), "..", "vault", "claude-offpage");
const env = {};
for (const [k, v] of Object.entries(process.env)) {
  if (/^(ANTHROPIC_API_KEY|OPENROUTER_API_KEY|ANTHROPIC_AUTH_TOKEN)$/.test(k)) continue;
  env[k] = v;
}
env.CLAUDE_CONFIG_DIR = claudeDir;
env.ENABLE_CLAUDEAI_MCP_SERVERS = "false";
env.CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC = "1";
env.ANTHROPIC_API_KEY = "";

const log = fs.createWriteStream(path.join(outDir, "claude-max.log"), { flags: "a" });
console.error(`model=${model} effort=${effort}`);
let finished = false;

const q = query({
  prompt,
  options: {
    cwd: outDir,
    model,
    systemPrompt: SYSTEM,
    tools: [],
    mcpServers: { browser: mcp },
    strictMcpConfig: true,
    allowedTools: toolNames,
    permissionMode: "dontAsk",
    effort,
    maxTurns: Number(process.env.OFFPAGE_CLAUDE_MAX_TURNS || 250),
    env,
    stderr: (data) => log.write(data),
  },
});

try {
  for await (const msg of q) {
    if (msg.type === "assistant") {
      for (const b of msg.message?.content || []) {
        if (b.type === "text" && b.text?.trim()) log.write(`\n[claude] ${b.text.slice(0, 500)}\n`);
        if (b.type === "tool_use") log.write(`\n[tool] ${b.name}\n`);
      }
    }
    if (msg.type === "result") {
      log.write(`\n[result] ${msg.subtype} cost=${msg.total_cost_usd ?? "?"} turns=${msg.num_turns ?? "?"}\n`);
      if (msg.subtype !== "success") console.error(String(msg.errors || msg.subtype));
    }
  }
  finished = fs.existsSync(path.join(outDir, "claude-result.json"));
} finally {
  log.end();
  if (browser) await browser.close().catch(() => {});
}

function platformIdFromOutDir(dir) {
  const base = path.basename(dir);
  const m = base.match(/^(.+)-\d{8}-\d{6}$/);
  return m ? m[1] : base;
}

function saveRecipe(result) {
  const platform = platformIdFromOutDir(outDir);
  const logPath = path.join(outDir, "claude-max.log");
  const logText = fs.existsSync(logPath) ? fs.readFileSync(logPath, "utf8") : "";
  const tools = [...logText.matchAll(/\[tool\]\s+(\S+)/g)].map((m) => m[1]);
  const recipeDir = path.resolve(outDir, "..", "..", "..", "recipes", platform);
  fs.mkdirSync(recipeDir, { recursive: true });
  const recipe = {
    platform,
    client: "roshan",
    saved_at: new Date().toISOString(),
    status: result.status || "",
    profile_url: result.profile_url || "",
    username: result.username || "",
    link_added: result.link_added ?? null,
    reason: result.reason || "",
    tool_sequence: tools,
    run_dir: outDir,
    placeholders: ["{brand.name}", "{brand.url}", "{brand.email}", "{brand.bio}", "{brand.logo}"],
    notes:
      "Replay for another brand: substitute placeholders in the reason/steps, reuse the same click path when the site UI is unchanged.",
  };
  fs.writeFileSync(path.join(recipeDir, "recipe.json"), JSON.stringify(recipe, null, 2));
  const md = [
    `# Recipe: ${platform}`,
    "",
    `- Status: ${recipe.status}`,
    `- Public URL: ${recipe.profile_url || "(none)"}`,
    `- Username: ${recipe.username || "(none)"}`,
    `- Link added: ${recipe.link_added}`,
    `- Saved: ${recipe.saved_at}`,
    `- Run: ${outDir}`,
    "",
    "## What happened / how to repeat",
    "",
    recipe.reason || "(no reason)",
    "",
    "## Tool sequence (this run)",
    "",
    ...(tools.length ? tools.map((t, i) => `${i + 1}. ${t}`) : ["(no tools logged)"]),
    "",
    "## Placeholders for other brands",
    "",
    "- `{brand.name}` company name",
    "- `{brand.url}` website (e.g. https://www.roshan.af/)",
    "- `{brand.email}` public contact email",
    "- `{brand.bio}` short bio",
    "- `{brand.logo}` path to logo file",
    "",
  ].join("\n");
  fs.writeFileSync(path.join(recipeDir, "recipe.md"), md);
  fs.writeFileSync(path.join(outDir, "recipe.md"), md);
  fs.copyFileSync(path.join(recipeDir, "recipe.json"), path.join(outDir, "recipe.json"));
  return recipeDir;
}

if (!finished) {
  // Still try to save a partial recipe from the log so retries keep context.
  const partial = {
    status: "no_result",
    reason: "Claude finished without browser_finish. See claude-max.log.",
  };
  try {
    saveRecipe(partial);
  } catch (_) {}
  console.error("Claude finished without browser_finish. See claude-max.log in the run folder.");
  process.exit(1);
}
const result = JSON.parse(fs.readFileSync(path.join(outDir, "claude-result.json"), "utf8"));
try {
  const dest = saveRecipe(result);
  console.error(`recipe saved → ${dest}`);
} catch (err) {
  console.error(`recipe save failed: ${err.message || err}`);
}
console.log(`${result.status}  user=${result.username || ""}  url=${result.profile_url || ""}`);
console.log(result.reason || "");
