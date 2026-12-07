"""Offline checks for the monthly pipeline. No network, no secrets.

    python -m content.selftest
"""
from __future__ import annotations

import os
import tempfile
from datetime import date
from pathlib import Path

from content.article_check import check
from content.build import todo_fields
from content.monthly import allowed_anchors, insert_articles, plan
from content.report import render_report
from content.schedule import article_keys, next_key, pace_reason
from content.write_monthly import write_piece
from lanes.api.blogger import auth_url as blogger_auth_url
from lanes.api.wpcom import auth_url as wpcom_auth_url


def _pack() -> dict:
    return {
        "client": "example",
        "approved": True,
        "brand": {
            "name": "Roshan",
            "legal_name": "Telecom Development Company Afghanistan LLC",
            "target_url": "https://www.roshan.af/",
            "anchor_text": "Roshan",
            "country": "Afghanistan",
            "city": "Kabul",
            "founded": 2002,
            "owner": "Aga Khan Fund for Economic Development (AKFED), sole shareholder",
            "bio_short": "Roshan is Afghanistan's leading total communications provider.",
            "bio_long": "Roshan offers 4G data and call plans.",
            "tags": ["Afghanistan telecom", "mobile network Afghanistan"],
            "anchors": [
                {"text": "Roshan", "weight": 50},
                {"text": "roshan.af", "weight": 20},
                {"text": "Roshan Afghanistan", "weight": 15},
                {"text": "Roshan 4G network", "weight": 10},
                {"text": "Afghanistan's fastest 4G network", "weight": 5},
            ],
            "facts": [
                "Covers all 34 provinces and 387 districts.",
                "About 6 million active subscribers.",
                "Has invested more than $700 million in Afghanistan's network.",
                "Runs a call center handling 250,000 calls a week.",
                "Sole shareholder is the Aga Khan Fund for Economic Development (AKFED).",
                "First company in Afghanistan certified as a B Corp.",
                "Named by Fortune among the Top 51 Companies Changing the World.",
                "Services include 4G data and call plans and the My Roshan app.",
            ],
        },
        "articles": [],
    }


def _good(anchor: str, url: str) -> dict:
    from content.article_check import WORDS_MIN, body_words
    sentence = "Readers can compare the published pages with the wording on the company's own site."
    md = f"## One\n\n{sentence}\n\n## Two\n\nThe company says it covers all 34 provinces. See [{anchor}]({url}) for the pages it publishes.\n\n## Three\n\n{sentence}\n"
    while body_words(md) < WORDS_MIN:
        md += sentence + "\n"
    return {
        "title": "How to read a company's published coverage figures",
        "tags": ["coverage", "network", "services"],
        "markdown": md,
    }


def main() -> int:
    fails = 0

    def expect(name: str, ok: bool, detail: str = "") -> None:
        nonlocal fails
        print(f"{name}: {'OK' if ok else 'FAIL'} {detail if not ok else ''}".rstrip())
        fails += not ok

    pack = _pack()
    anchors = allowed_anchors(pack)
    expect("1. anchors are brand or URL only", anchors == ["Roshan", "roshan.af", "Roshan Afghanistan"], str(anchors))
    pieces = plan(pack, "2026-12", ["mataroa", "netlify"])
    keys = [p.article_key for p in pieces if p.platform_id is None]
    expect("2. plan makes three article keys", keys == article_keys("2026-12"), str(keys))
    expect("3. each article has an override per platform",
           sum(1 for p in pieces if p.platform_id) == 6 and all(p.anchor in anchors for p in pieces))

    url = pack["brand"]["target_url"]
    allowed = " ".join(pack["brand"]["facts"]) + " 2002"
    draft = _good("Roshan", url)
    # Trim or pad toward the word window by repeating a safe sentence.
    from content.article_check import body_words
    while body_words(draft["markdown"]) < 430:
        draft["markdown"] += " Readers can compare the published pages with the wording on the company's own site.\n"
    problems = check(draft, target_url=url, anchor="Roshan", allowed_anchors=anchors,
                     allowed_text=allowed, others=[], avoid_words=[])
    expect("4. a clean draft passes", not problems, str(problems))

    cases = {
        "two links": draft["markdown"] + f" Also [Roshan]({url}).",
        "wrong anchor": draft["markdown"].replace("[Roshan]", "[click here]"),
        "other link": draft["markdown"] + " [x](https://example.com)",
        "invented number": draft["markdown"] + " It serves 12 million people.",
        "banned phrase": draft["markdown"] + " A game-changer for sure.",
        "keyword anchor": None,
    }
    for name, md in cases.items():
        if name == "keyword anchor":
            hit = "Roshan 4G network" not in anchors and "fastest" not in " ".join(anchors).lower()
        else:
            found = check({**draft, "markdown": md}, target_url=url, anchor="Roshan", allowed_anchors=anchors,
                          allowed_text=allowed, others=[], avoid_words=[])
            hit = any(k in " ".join(found) for k in ("exactly one", "link text", "no other links", "not in the approved", "banned"))
        expect(f"5. catches {name}", hit, "")

    copy = check({**draft, "title": "Another title that is long enough here"}, target_url=url, anchor="Roshan",
                 allowed_anchors=anchors, allowed_text=allowed,
                 others=[{"key": "x", "title": "t", "markdown": draft["markdown"]}], avoid_words=[])
    expect("6. catches a copy of another piece", any("too similar" in x for x in copy), str(copy))

    gated = todo_fields({"articles": [{"key": "2026-12-a", "review": "TODO: a person must approve"}]})
    expect("7. TODO in an article closes the publish gate", bool(gated), str(gated))

    expect("8. December article a waits until the 4th", next_key("2026-12", date(2026, 12, 3), set()) is None)
    expect("9. one key per run even if several are due",
           next_key("2026-12", date(2026, 12, 26), set()) == "2026-12-a")
    expect("10. the next key waits until the next run",
           next_key("2026-12", date(2026, 12, 26), {"2026-12-a"}) == "2026-12-b")
    reason = pace_reason(
        [{"platform_id": "mataroa", "content_key": "2026-12-a", "run_status": "published", "created_at": "2026-12-04T09:00:00"}],
        "mataroa", "2026-12-b", date(2026, 12, 4),
    )
    expect("11. a second item the same day is refused", bool(reason), str(reason))
    full = [
        {"platform_id": "mataroa", "content_key": f"2026-12-{letter}", "run_status": "published", "created_at": f"2026-12-{day}T09:00:00"}
        for letter, day in (("a", "04"), ("b", "14"), ("c", "24"))
    ]
    expect("12. rerun of an existing monthly key is allowed", pace_reason(full, "mataroa", "2026-12-a", date(2026, 12, 28)) is None)
    two = full[:2]
    expect("12b. a later article on a new day is allowed", pace_reason(two, "mataroa", "2026-12-c", date(2026, 12, 24)) is None)

    report = render_report("roshan", "2026-12", [
        {"platform_id": "mataroa", "content_key": "2026-12-a", "live_url": "https://example.test/a",
         "link_rel": "dofollow", "noindex": 0, "run_status": "verified", "failure_reason": None},
    ])
    expect("13. report names rel, noindex and totals",
           "rel" in report and "noindex" in report and "New links verified this month: 1" in report
           and "New linking websites" in report)

    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        env_file = root / "shared.env"
        clients = root / "clients"
        clients.mkdir()
        env_file.write_text("OPENROUTER_API_KEY=shared-llm\nNETLIFY_TOKEN=shared-should-not-leak\nWPCOM_CLIENT_ID=app-id\nWPCOM_CLIENT_SECRET=app-secret\nWPCOM_REDIRECT_URI=http://localhost/cb\n")
        (clients / "acme.env").write_text("NETLIFY_TOKEN=client-token\n")
        os.environ["OFFPAGE_ENV_FILE"] = str(env_file)
        os.environ["OFFPAGE_CLIENTS_DIR"] = str(clients)
        from common.env import clear_cache, client_env, client_has, env, shared_has
        clear_cache()
        expect("14. shared file still has the platform token", shared_has("NETLIFY_TOKEN"))
        expect("15. other client has no Netlify key of its own", not client_has("other", "NETLIFY_TOKEN"))
        with client_env("acme"):
            got = env().get("NETLIFY_TOKEN")
            llm = env().get("OPENROUTER_API_KEY")
        expect("16. active client uses its own platform token", got == "client-token")
        expect("17. active client still sees the shared LLM key", llm == "shared-llm")
        with client_env("other"):
            missing = env().get("NETLIFY_TOKEN")
        expect("18. a client without a key does not inherit the shared platform token", missing is None)
        clear_cache()
        # WordPress.com auth URL must carry the client id and not the secret.
        url_wp = wpcom_auth_url()
        expect("19. WordPress.com auth URL has no client secret", "app-secret" not in url_wp and "client_id=app-id" in url_wp)
        client_json = root / "google.json"
        client_json.write_text('{"installed": {"client_id": "gid", "client_secret": "gsecret", "redirect_uris": ["http://localhost"]}}')
        env_file.write_text(env_file.read_text() + f"GOOGLE_OAUTH_CLIENT_JSON={client_json}\n")
        clear_cache()
        url_b = blogger_auth_url()
        expect("20. Blogger auth URL has no client secret", "gsecret" not in url_b and "client_id=gid" in url_b and "blogger" in url_b)

        pack_path = root / "client.yaml"
        pack_path.write_text("client: acme\napproved: true\narticles:\n  - key: intro\n    title: Old\n    body: old\n    overrides: {}\n\ntemplates:\n  article_body: hello\n")
        inserted = insert_articles(pack_path, [{
            "key": "2026-12-a",
            "review": "TODO: a person must approve this article before it can be published",
            "title": "A title",
            "tags": ["coverage"],
            "body": "Line one.\n\nSee [Roshan](https://www.roshan.af/).\n",
            "overrides": {"mataroa": {"title": "Other title", "tags": ["network"], "body": "Different wording.\n"}},
        }])
        loaded = __import__("yaml").safe_load(pack_path.read_text())
        expect("21. article insert keeps the old article and the TODO",
               inserted == ["2026-12-a"] and loaded["articles"][0]["key"] == "intro"
               and "TODO" in loaded["articles"][1]["review"]
               and loaded["templates"]["article_body"] == "hello"
               and "Different wording" in loaded["articles"][1]["overrides"]["mataroa"]["body"])
        os.environ.pop("OFFPAGE_ENV_FILE", None)
        os.environ.pop("OFFPAGE_CLIENTS_DIR", None)
        clear_cache()

    calls = []

    def bad_call(system, user, temp):
        calls.append(1)
        return ({"title": "x", "tags": [], "markdown": "short"}, 0.0)

    piece = next(p for p in pieces if p.platform_id is None)
    out = write_piece(pack, piece, [], call=bad_call)
    expect("22. writer stops after the try cap when the draft never passes",
           len(calls) == 3 and bool(out["problems"]))

    from lanes.api.blogger import preview as blogger_preview
    from lanes.api.wpcom import preview as wp_preview
    from lanes.api.base import Post
    post = Post("roshan", "blogger", "2026-12-a", "Title", "body", "<p>body</p>", url, "Roshan", ["coverage"])
    expect("23. Blogger and WordPress.com preview without a network call",
           "Blogger draft" in blogger_preview(post) and "WordPress.com draft" in wp_preview(post))

    print("\nself-test", "PASSED" if not fails else f"FAILED ({fails})")
    return 1 if fails else 0


if __name__ == "__main__":
    raise SystemExit(main())
