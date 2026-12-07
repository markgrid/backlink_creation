# Signup recipes

One folder per platform. Written automatically after each Claude Max signup run.

- `recipe.md` — human-readable steps / outcome (placeholders `{brand.*}` for replay on another client)
- `recipe.json` — machine-readable copy + tool sequence from that run

Filled by `claude-max/src/signup.mjs` while `out/run-claude-remaining-555.sh` (and any `./claude-signup.sh`) runs.
