#!/usr/bin/env bash
# One-time Google sign-in for a client's robot Chrome profile (profiles/<client>/).
# Starts the robot's Chrome on a virtual screen and shows that screen in a web page (noVNC),
# reachable ONLY on this server's 127.0.0.1:6080 (open it through an SSH / VS Code port forward).
# Stop with Ctrl-C (or `docker stop offpage-login`) once signed in; nothing stays running.
set -euo pipefail
cd "$(dirname "$0")"
CLIENT="${1:?usage: ./login.sh <client>}"
mkdir -p "profiles/$CLIENT"
rm -f "profiles/$CLIENT"/Singleton{Lock,Cookie,Socket}   # stale lock from an earlier container
PASS="$(head -c 12 /dev/urandom | base64 | tr -dc 'A-Za-z0-9' | head -c 8)"
echo "Viewer password (this session only): $PASS"
echo "Open http://localhost:6080/vnc.html after forwarding port 6080 from this server."
exec docker run --rm --init --name offpage-login \
  --label project=offpage-runner --hostname offpage-runner \
  --cpus 2 --memory 4g --shm-size 1g \
  -p 127.0.0.1:6080:6080 \
  -e VNCPASS="$PASS" -e CLIENT="$CLIENT" \
  -v "$PWD":/app -w /app \
  offpage-runner:latest bash -c '
    Xvfb :99 -screen 0 1440x900x24 -nolisten tcp & export DISPLAY=:99; sleep 1
    x11vnc -display :99 -localhost -forever -shared -passwd "$VNCPASS" -quiet -bg -o /tmp/x11vnc.log
    websockify --web /usr/share/novnc 6080 localhost:5900 >/tmp/novnc.log 2>&1 &
    exec google-chrome --no-sandbox --no-first-run --no-default-browser-check \
      --user-data-dir="/app/profiles/$CLIENT" --window-position=0,0 --window-size=1440,900 \
      https://accounts.google.com/
  '
