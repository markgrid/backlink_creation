/**
 * One signup, driven by a local Cursor agent plus the browser MCP server.
 * Chrome must already be listening (./cursor-signup.sh starts it).
 *
 *   node src/run.mjs --task <task.txt> --out <rundir> --cdp http://127.0.0.1:9400
 */
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
import { Agent, CursorAgentError } from "@cursor/sdk";
import { resolveCdp } from "./brightdata.mjs";

const here = path.dirname(fileURLToPath(import.meta.url));
const root = path.resolve(here, "..");

function arg(name, fallback = "") {
  const i = process.argv.indexOf(name);
  return i >= 0 && process.argv[i + 1] ? process.argv[i + 1] : fallback;
}

const taskPath = arg("--task");
const outDir = arg("--out");
const cdp = resolveCdp(arg("--cdp", ""));
const model = process.env.OFFPAGE_CURSOR_MODEL || "composer-2.5";
const modelParams = model === "composer-2.5" ? [{ id: "fast", value: "true" }] : undefined;
if (!taskPath || !outDir) {
  console.error("usage: node src/run.mjs --task <task.txt> --out <rundir> [--cdp URL]");
  process.exit(2);
}
if (!process.env.CURSOR_API_KEY) {
  console.error("CURSOR_API_KEY is not set");
  process.exit(2);
}

const task = fs.readFileSync(taskPath, "utf8");
const maxActions = Number(process.env.OFFPAGE_CURSOR_MAX_ACTIONS || 250);
const prompt = `Do the task below in the Chrome window that is already open. Use only the browser tools: browser_look, browser_goto, browser_click, browser_click_xy, browser_type, browser_press, browser_upload, browser_finish.

Do not read files, do not search the repo, and do not run shell commands. The task text already has the facts, the signup URL, and the Google password.

Work in as few actions as you can. Prefer Google sign-in, then the free plan, then the profile and the one website link. If the page is a human-check, a phone wall, or a paid wall after a few real tries, call browser_finish with that status. You have ${maxActions} browser actions. Call browser_finish before you run out.

TASK:
${task}`;

const log = fs.createWriteStream(path.join(outDir, "cursor-max.log"), { flags: "a" });
const browser = {
  type: "stdio",
  command: "node",
  args: [path.join(root, "src", "browser-mcp.mjs")],
  cwd: root,
  env: {
    ...process.env,
    CDP_URL: cdp,
    OUT_DIR: outDir,
    PATH: process.env.PATH || "",
  },
};

let agent;
try {
  agent = await Agent.create({
    apiKey: process.env.CURSOR_API_KEY,
    model: { id: model, params: modelParams },
    name: "offpage cursor signup",
    local: { cwd: root, settingSources: [] },
    mcpServers: { browser },
  });
  log.write(`agent ${agent.agentId}\n`);
  const run = await agent.send(prompt, { mcpServers: { browser } });
  log.write(`run ${run.id} model=${model} maxActions=${maxActions}\n`);
  console.log(`agent=${agent.agentId} run=${run.id}`);
  let browserActions = 0;
  let capped = false;
  for await (const event of run.stream()) {
    if (event.type === "assistant") {
      for (const block of event.message?.content || []) {
        if (block.type === "text" && block.text?.trim()) log.write(`\n[cursor] ${block.text.slice(0, 500)}\n`);
      }
    }
    if (event.type === "tool_call" && event.name) {
      log.write(`\n[tool] ${event.name}\n`);
      const name = String(event.name);
      if (name === "mcp" || name.includes("browser")) {
        browserActions += 1;
        if (!capped && browserActions >= maxActions) {
          capped = true;
          log.write(`\n[cap] ${browserActions} browser actions, cancelling\n`);
          await run.cancel();
        }
      }
    }
  }
  const result = await run.wait();
  log.write(`\n[result] ${result.status}\n`);
  if (result.status === "error") {
    console.error(result.result || "cursor run error");
    process.exitCode = 2;
  }
} catch (err) {
  const retry = err instanceof CursorAgentError && err.isRetryable ? " retryable" : "";
  console.error(`${err instanceof Error ? err.message : String(err)}${retry}`);
  log.write(`\n[error] ${err instanceof Error ? err.stack || err.message : String(err)}\n`);
  process.exitCode = 1;
} finally {
  if (agent) await agent.close();
  log.end();
}

const resultFile = path.join(outDir, "cursor-result.json");
if (!fs.existsSync(resultFile)) {
  console.error("Cursor finished without browser_finish. See cursor-max.log in the run folder.");
  process.exit(process.exitCode || 1);
}
const recorded = JSON.parse(fs.readFileSync(resultFile, "utf8"));
console.log(`${recorded.status}  user=${recorded.username || ""}  url=${recorded.profile_url || ""}`);
console.log(recorded.reason || "");
