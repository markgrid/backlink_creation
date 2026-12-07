#!/usr/bin/env bash
# Sign this server's off-page sandbox into Claude Max (separate from other Claude sessions).
# The browser for the login opens on a virtual screen: forward port 6081 and open the noVNC page.
#   ./claude-login.sh
set -euo pipefail
cd "$(dirname "$0")"
DIR="$PWD/vault/claude-offpage"
mkdir -p "$DIR"
chmod 700 "$DIR"
export CLAUDE_CONFIG_DIR="$DIR"
if [[ ! -f "$DIR/.credentials.json" && -f "$HOME/.claude/.credentials.json" ]]; then
  cp -a "$HOME/.claude/.credentials.json" "$DIR/.credentials.json"
  chmod 600 "$DIR/.credentials.json"
  echo "Copied the existing Claude Max login on this server into vault/claude-offpage."
fi
echo "Claude config: $CLAUDE_CONFIG_DIR"
claude auth status || true
if claude auth status 2>/dev/null | grep -q '"loggedIn": true'; then
  echo "Already signed in with Claude Max. Nothing else to do."
  exit 0
fi
echo
echo "A login browser will open on port 6081 (forward it, then open http://localhost:6081/vnc.html)."
echo "Press Ctrl-C when claude auth status shows loggedIn."
PASS="$(head -c 12 /dev/urandom | base64 | tr -dc 'A-Za-z0-9' | head -c 8)"
echo "Viewer password: $PASS"
docker image inspect offpage-runner:latest >/dev/null
exec docker run --rm --init --name offpage-claude-login \
  --label project=offpage-runner --hostname offpage-runner \
  --cpus 1 --memory 2g --shm-size 512m \
  -p 127.0.0.1:6081:6080 \
  -e VNCPASS="$PASS" -e CLAUDE_CONFIG_DIR=/claude \
  -v "$DIR":/claude \
  -v "$HOME/.local/bin/claude":/usr/local/bin/claude:ro \
  offpage-runner:latest bash -c '
    Xvfb :99 -screen 0 1280x800x24 -nolisten tcp & export DISPLAY=:99; sleep 1
    x11vnc -display :99 -localhost -forever -shared -passwd "$VNCPASS" -quiet -bg -o /tmp/x11vnc.log
    websockify --web /usr/share/novnc 6080 localhost:5900 >/tmp/novnc.log 2>&1 &
    exec claude auth login
  '
