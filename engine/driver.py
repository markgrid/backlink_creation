"""Step 2 page driver: browser-use on local Chrome or Bright Data Scraping Browser.

- Default local: real Google Chrome under Xvfb, persistent profile in profiles/<client>/.
- Bright Data: set OFFPAGE_BROWSER=brightdata and vault/brightdata.env (zone user+password).
- The model goes through OpenRouter (OPENROUTER_MODEL_DRIVER), same key as common/llm.py.

Smoke test (read-only, a few cents):  ./run -m engine.driver --smoke
"""
from __future__ import annotations

import argparse
import asyncio
from pathlib import Path

from browser_use import Agent, Browser, ChatOpenAI

from engine.agent_rules import AGENT_RULES
from engine import brightdata as bd
from engine import scrape_proxy as sp
from common.env import need
from common.llm import BASE_URL, model
from common.sources import ROOT

CHROME = "/usr/bin/google-chrome"
PROFILES = ROOT / "profiles"

def llm() -> ChatOpenAI:
    (key,) = need("OPENROUTER_API_KEY")
    return ChatOpenAI(model("driver"), api_key=key, base_url=BASE_URL)


def browser(client: str | None = None, allowed_domains: list[str] | None = None, keep_alive: bool = False) -> Browser:
    """Local Chrome, Bright Data Browser API, or local Chrome already started with a residential proxy (CDP)."""
    if bd.browser_mode() == "brightdata":
        return Browser(cdp_url=bd.cdp_url(), keep_alive=keep_alive, allowed_domains=allowed_domains)
    # Proxied local Chrome is started in engine.signup (async). Smoke tests stay on plain local Chrome.
    kw = {}
    if client:
        d = PROFILES / client
        d.mkdir(parents=True, exist_ok=True)
        kw["user_data_dir"] = str(d)
    return Browser(
        "chromium",
        executable_path=CHROME,
        headless=False,  # headed under xvfb-run (./run)
        allowed_domains=allowed_domains,
        keep_alive=keep_alive,
        **kw,
    )


async def run(task: str, client: str | None = None, allowed_domains: list[str] | None = None,
              sensitive_data: dict | None = None, workspace: Path | None = None):
    agent = Agent(
        task,
        llm=llm(),
        browser=browser(client, allowed_domains),
        extend_system_message=AGENT_RULES,
        sensitive_data=sensitive_data,
        workspace=str(workspace) if workspace else None,
    )
    return await agent.run()


def _summary(result) -> str:
    j = getattr(result, "judgement", None)
    lines = [f"result: {result.final_result()!r}"]
    if j is not None:
        lines.append(f"judge: success={getattr(j, 'success', None)} captcha/bot-block={getattr(j, 'bot_block_or_captcha_detected', None)}")
        if getattr(j, "failure_reason", None):
            lines.append(f"judge failure: {j.failure_reason}")
    cost = getattr(result, "cost_usd", None)
    if cost is not None:
        lines.append(f"cost: ${cost:.4f}")
    return "\n".join(lines)


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--smoke", action="store_true", help="read-only test on example.com")
    a = p.parse_args()
    if not a.smoke:
        p.print_help()
        return
    res = asyncio.run(run(
        "Open https://example.com and report the exact text of the main heading. Do not click anything.",
        allowed_domains=["example.com", "*.example.com"],
    ))
    print(_summary(res))


if __name__ == "__main__":
    main()
