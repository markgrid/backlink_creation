#!/bin/bash
# Creates ONE unpublished draft on Dev.to to prove the API key works. Nothing goes public.
set -euo pipefail
cd "$(dirname "$0")"; source .env
[ -n "${DEVTO_API_KEY:-}" ] || { echo "DEVTO_API_KEY is empty in .env"; exit 1; }
curl -sS -X POST https://dev.to/api/articles \
  -H "api-key: $DEVTO_API_KEY" -H "Content-Type: application/json" \
  -d '{"article":{"title":"API test draft (delete me)","body_markdown":"Test from backlink-runner. Link: [MarkGrid](https://markgrid.ai)","published":false,"tags":["test"]}}' \
  | python3 -c 'import json,sys;d=json.load(sys.stdin);print({k:d.get(k) for k in ("id","published","url","error","status")})'
