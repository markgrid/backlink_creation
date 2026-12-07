/**
 * Bright Data Scraping Browser CDP URL + reconnect helpers.
 * Prefers OFFPAGE_RUNNER/vault/brightdata.env, then local vault/brightdata.env.
 */
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

const here = path.dirname(fileURLToPath(import.meta.url));
const cursorRoot = path.resolve(here, "..");
const runnerRoot = process.env.OFFPAGE_RUNNER || "/root/offpage-runner";

function loadVault() {
  const out = {};
  for (const f of [
    path.join(runnerRoot, "vault", "brightdata.env"),
    path.join(cursorRoot, "vault", "brightdata.env"),
  ]) {
    if (!fs.existsSync(f)) continue;
    for (const line of fs.readFileSync(f, "utf8").split("\n")) {
      const t = line.trim();
      if (!t || t.startsWith("#") || !t.includes("=")) continue;
      const i = t.indexOf("=");
      const k = t.slice(0, i).trim();
      if (out[k] === undefined) out[k] = t.slice(i + 1).trim().replace(/^["']|["']$/g, "");
    }
  }
  return out;
}

const vault = loadVault();
function get(name, fallback = "") {
  return String(process.env[name] || vault[name] || fallback).trim();
}

export function browserMode() {
  const m = get("OFFPAGE_BROWSER", "local").toLowerCase();
  if (["brightdata", "bright", "bd", "scraping_browser"].includes(m)) return "brightdata";
  return "local";
}

export function navTimeoutMs() {
  const n = Number(get("OFFPAGE_NAV_TIMEOUT_MS", "90000"));
  return Number.isFinite(n) && n >= 15000 ? n : 90000;
}

export function actionTimeoutMs() {
  const n = Number(get("OFFPAGE_ACTION_TIMEOUT_MS", "30000"));
  return Number.isFinite(n) && n >= 5000 ? n : 30000;
}

export function cdpUrl() {
  const full = get("BRIGHTDATA_BROWSER_WS");
  if (full) return full;

  let auth = get("BRIGHTDATA_AUTH");
  if (!auth) {
    let user = get("BRIGHTDATA_USERNAME");
    const password = get("BRIGHTDATA_PASSWORD");
    const customer = get("BRIGHTDATA_CUSTOMER");
    const zone = get("BRIGHTDATA_ZONE");
    if (!user && customer && zone) user = `brd-customer-${customer}-zone-${zone}`;
    if (user && password) auth = `${user}:${password}`;
  }
  if (!auth || !auth.includes(":")) {
    throw new Error(
      "Bright Data is enabled but credentials are incomplete. " +
        "Set BRIGHTDATA_PASSWORD (zone password) in offpage-runner/vault/brightdata.env " +
        "(or BRIGHTDATA_BROWSER_WS / BRIGHTDATA_AUTH).",
    );
  }
  const i = auth.indexOf(":");
  const user = encodeURIComponent(auth.slice(0, i));
  const password = encodeURIComponent(auth.slice(i + 1));
  return `wss://${user}:${password}@brd.superproxy.io:9222`;
}

export function resolveCdp(cliCdp = "") {
  const given = String(cliCdp || "").trim();
  if (/^wss?:\/\//i.test(given)) return given;
  if (browserMode() === "brightdata") return cdpUrl();
  return given || "http://127.0.0.1:9400";
}

export async function connectOverCdp(chromium, endpoint, { retries = 3 } = {}) {
  let last;
  for (let attempt = 1; attempt <= retries; attempt++) {
    try {
      return await chromium.connectOverCDP(endpoint);
    } catch (err) {
      last = err;
      const msg = err instanceof Error ? err.message : String(err);
      console.error(`Bright Data / CDP connect failed (try ${attempt}/${retries}): ${msg}`);
      if (attempt < retries) await new Promise((r) => setTimeout(r, 1500 * attempt));
    }
  }
  throw last;
}

export function isDisconnectError(err) {
  const msg = String(err?.message || err || "").toLowerCase();
  return /target closed|browser has been closed|connection.*(reset|closed|refused)|websocket|cdp|econn|socket/i.test(msg);
}
