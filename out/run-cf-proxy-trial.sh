#!/bin/bash
# browser-use + local Roshan Chrome + Scrape.do residential proxy on a few CF sites.
set -uo pipefail
cd /root/offpage-runner
set -a
source vault/scrape.env
# ensure local chrome, not Bright Data browser
export OFFPAGE_BROWSER=local
export OFFPAGE_HTTP_PROXY=scrape_do
set +a
SUM=out/queue-cf-proxy-trial-summary.txt
OUT=out/queue-cf-proxy-trial-outcomes.tsv
QUEUE=out/queue-cf-proxy-trial.txt
echo -e "platform\texit\tstatus\turl\treason\tbrowser" > "$OUT"
echo "start $(date -u +%Y-%m-%dT%H:%M:%SZ) proxy=$OFFPAGE_HTTP_PROXY browser=$OFFPAGE_BROWSER" >> "$SUM"
while read -r p; do
  [[ -n "$p" ]] || continue
  echo "BEGIN $p $(date -u +%H:%M:%S)" >> "$SUM"
  ./run signup --client roshan --platform "$p" --parallel --max-steps 50 \
    > "out/cf-proxy-$p.log" 2>&1
  ec=$?
  echo "END $p exit=$ec $(date -u +%H:%M:%S)" >> "$SUM"
  RUN=$(ls -td "out/signup/roshan/${p}-"* 2>/dev/null | head -1)
  python3 - "$p" "$ec" "$RUN" >> "$OUT" << 'PY'
import json, sys, os
p, ec, run = sys.argv[1:4]
status=url=reason=browser=""
rf=os.path.join(run,"result.json") if run else ""
if rf and os.path.isfile(rf):
    meta=json.load(open(rf))
    r=meta.get("result") or {}
    status=r.get("status") or ""
    url=(r.get("profile_url") or "").replace("\t"," ")[:400]
    reason=(r.get("reason") or "").replace("\t"," ").replace("\n"," ")[:600]
    browser=meta.get("browser") or ""
else:
    status="no_result"; reason="exit %s, no result.json"%ec
print(f"{p}\t{ec}\t{status}\t{url}\t{reason}\t{browser}", flush=True)
PY
done < "$QUEUE"
echo "batch done $(date -u +%Y-%m-%dT%H:%M:%SZ)" >> "$SUM"
