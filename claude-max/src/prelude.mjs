/**
 * Do the steps that are the same on every site. Sonnet is not called.
 * Writes claude-result.json when the page is already a wall or the link is done.
 * Otherwise writes script-note.txt and leaves the page for Sonnet.
 *
 *   node src/prelude.mjs --task <task.txt> --out <rundir> --cdp http://127.0.0.1:9300
 */
import fs from "node:fs";
import path from "node:path";
import { chromium } from "playwright-core";
import { actionTimeoutMs, connectOverCdp, isDisconnectError, navTimeoutMs, resolveCdp } from "./brightdata.mjs";

function arg(name, fallback = "") {
  const i = process.argv.indexOf(name);
  return i >= 0 && process.argv[i + 1] ? process.argv[i + 1] : fallback;
}

const taskPath = arg("--task");
const cdp = resolveCdp(arg("--cdp", ""));
const outDir = arg("--out");
const NAV_MS = navTimeoutMs();
const ACT_MS = actionTimeoutMs();
if (!taskPath || !cdp || !outDir) {
  console.error("usage: node src/prelude.mjs --task <task.txt> --out <rundir> --cdp URL");
  process.exit(2);
}

const task = fs.readFileSync(taskPath, "utf8");
const grab = (re) => {
  const m = task.match(re);
  return m ? m[1].trim() : "";
};
const signupUrl = grab(/Signup URL:\s*(\S+)/);
const email = grab(/GOOGLE ACCOUNT PASSWORD for\s+(\S+?):/);
const password = grab(/GOOGLE ACCOUNT PASSWORD for\s+\S+?:\s*(\S+)/);
const displayName = grab(/display name:\s*([^·\n]+)/) || "Roshan";
const bio = grab(/short bio:\s*(.+)/);
const website = grab(/website:\s*(\S+)/) || "https://www.roshan.af/";
const WALL = /verify you are human|are you a robot|sorry, you have been blocked|just a moment|security check|unusual traffic|access denied|ray id|captcha/i;
const PHONE = /phone number|sms code|verify your phone/i;
const PAID = /add a card|credit card|payment method|upgrade to continue/i;

const doneSteps = [];
function note(line) {
  doneSteps.push(line);
  console.error(line);
}

function finish(status, reason, extra = {}) {
  const result = { status, reason, link_added: Boolean(extra.link_added), profile_url: extra.profile_url || "", username: extra.username || "" };
  fs.writeFileSync(path.join(outDir, "claude-result.json"), JSON.stringify(result, null, 2));
  console.log(`${status}  url=${result.profile_url}`);
  console.log(reason);
}

let browser;
let page;
let ctx;

async function bindBrowser(b) {
  browser = b;
  browser.on("disconnected", () => {
    browser = undefined;
    ctx = undefined;
    page = undefined;
  });
  ctx = browser.contexts()[0] || (await browser.newContext());
  ctx.on("page", (p) => { page = p; });
}

async function getPage() {
  try {
    if (!browser || !browser.isConnected()) {
      await bindBrowser(await connectOverCdp(chromium, cdp));
    }
    if (!ctx) ctx = browser.contexts()[0] || (await browser.newContext());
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

async function bodyOf(p) {
  try {
    return await p.locator("body").innerText({ timeout: Math.min(ACT_MS, 20000) });
  } catch {
    return "";
  }
}

async function clickText(p, pattern) {
  const loc = p.getByText(pattern, { exact: false }).first();
  if (!(await loc.isVisible({ timeout: 2500 }).catch(() => false))) return false;
  await loc.click({ timeout: ACT_MS });
  await p.waitForTimeout(1200);
  return true;
}

async function fillLabel(p, label, value) {
  if (!value) return false;
  const loc = p.getByLabel(label, { exact: false }).first();
  if (!(await loc.isVisible({ timeout: 1500 }).catch(() => false))) return false;
  const current = await loc.inputValue().catch(() => "");
  if (current && current.trim()) return false;
  await loc.fill(value);
  return true;
}

try {
  if (!signupUrl) {
    note("No signup URL in the task. Sonnet has the page from here.");
  } else {
    const p = await getPage();
    await p.goto(signupUrl, { waitUntil: "domcontentloaded", timeout: NAV_MS });
    await p.waitForTimeout(1500);
    let body = await bodyOf(p);
    note(`Opened ${p.url()}`);
    if (WALL.test(body)) {
      finish("blocked_challenge", "The signup page is a human-check or a block. The script stopped before calling Sonnet.");
      process.exit(0);
    }
    if (PHONE.test(body) && !/email|google/i.test(body)) {
      finish("blocked_phone", "The page asks for a phone number and shows no Google or email path.");
      process.exit(0);
    }
    if (PAID.test(body) && !/free/i.test(body)) {
      finish("blocked_paid", "The page asks for a card before a free profile can be created.");
      process.exit(0);
    }
    const google = /continue with google|sign in with google|sign up with google|log in with google/i;
    if (await clickText(p, google)) note("Clicked Google sign-in.");
    await p.waitForTimeout(1000);
    const current = await getPage();
    if (email && await clickText(current, new RegExp(email.replace(/[.*+?^${}()|[\]\\]/g, "\\$&"), "i"))) {
      note("Chose the Roshan Google account.");
    }
    const pass = current.locator("input[type=password]").first();
    if (password && await pass.isVisible({ timeout: 2000 }).catch(() => false)) {
      await pass.fill(password);
      if (!(await clickText(current, /^next$/i))) await current.keyboard.press("Enter");
      note("Typed the Google password and continued.");
      await current.waitForTimeout(1500);
    }
    const form = await getPage();
    if (await fillLabel(form, /full name|display name|^name$/i, displayName)) note("Filled the name.");
    if (await fillLabel(form, /bio|about|description/i, bio)) note("Filled the bio.");
    if (await fillLabel(form, /website|web site|url|homepage/i, website)) note("Filled the website.");
    body = await bodyOf(form);
    if (website && body.includes("roshan.af") && /published|your profile|public/i.test(body)) {
      finish("done", "The script filled the page and the website is visible.", { profile_url: form.url(), link_added: true });
      process.exit(0);
    }
  }
  const p = page;
  const where = p ? p.url() : signupUrl;
  const text = [
    "Script progress:",
    ...doneSteps,
    `Stopped on: ${where || "unknown"}`,
    "Continue from this page. The name, bio, and website may already be filled.",
  ].join("\n");
  fs.writeFileSync(path.join(outDir, "script-note.txt"), text);
} catch (err) {
  const text = ["Script progress:", ...doneSteps, `Script stopped: ${err.message || err}`, "Continue from the open page."].join("\n");
  fs.writeFileSync(path.join(outDir, "script-note.txt"), text);
  console.error(err.message || err);
} finally {
  if (browser) await browser.close().catch(() => {});
}
