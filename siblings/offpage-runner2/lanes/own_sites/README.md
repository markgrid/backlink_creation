# own_sites adapter

Writes distinct ~500-word Roshan posts with Gemini (OpenRouter) and publishes them on the five own blog sites
(marketingsignaljournal.info, aicitationreport.blog, socialsignalreview.info, geobenchmark.info, airesearchguide.info).

Run from `/root/offpage-runner2`: `python3 -m lanes.own_sites <plan|check|selftest|write|publish|rebuild|verify|run|status>`.

A later month is a new set, not a rewrite of the first 15: `python3 -m lanes.own_sites plan --client roshan --month 2026-12`.
That plans 3 new posts per site (keys like `2026-12-geobenchmark-a`) for any client that has an identity pack.
`write --month 2026-12 --go` stores drafts only. `publish --month` refuses: a paid client link on these blogs must be
`rel="sponsored"`, and the live renderer does not add that for client URLs yet. Do not push the llm-blog repo.
Nothing writes, publishes or rebuilds without `--go`.

Flow: `plan` (15 recipes, 3 per site) -> `write --go` (Gemini, checked by `validate.py`, drafts in `out/own_sites/drafts/`)
-> `publish --go` (one Sanity `createOrReplace` per post, id `post-<slug>`, so reruns never duplicate)
-> `rebuild --go` (the sites are static) -> `verify` (open the live page logged out, find the one link).

Why the posts differ: each recipe has its own angle, format, voice, opener, facts, anchor, link position, wanted/avoided
words. `validate.py` also rejects a draft that shares more than 10% of its 5-word runs with another post.

Keys (never printed): `OPENROUTER_API_KEY` from /root/offpage-runner/.env, `SANITY_API_WRITE_TOKEN_<SITE>` from
/root/markgrid-autoposter/llm-blog/.env.local (override with OFFPAGE_EXTRA_ENV). Model: OFFPAGE_OWN_MODEL (default
google/gemini-3.8-flash). Facts come only from identity/roshan.yaml.
