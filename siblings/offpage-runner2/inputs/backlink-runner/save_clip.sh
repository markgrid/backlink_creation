#!/bin/bash
# Usage: ./save_clip.sh VAR_NAME
# Moves the macOS clipboard into .env as VAR_NAME=<value> without printing it, then clears the clipboard.
set -euo pipefail
cd "$(dirname "$0")"
name="$1"; val="$(pbpaste | tr -d '\r\n')"
[ -n "$val" ] || { echo "clipboard empty"; exit 1; }
touch .env; chmod 600 .env
python3 - "$name" "$val" <<'PY'
import sys,re
n,v=sys.argv[1],sys.argv[2]; p='.env'; s=open(p).read()
line=f"{n}={v}"
s=re.sub(rf"^{re.escape(n)}=.*$", line, s, flags=re.M) if re.search(rf"^{re.escape(n)}=", s, re.M) else s.rstrip("\n")+"\n"+line+"\n"
open(p,'w').write(s)
PY
printf '' | pbcopy
echo "saved $name (length ${#val}, starts ${val:0:3}…)"
