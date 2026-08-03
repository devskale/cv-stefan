#!/usr/bin/env bash
# Web-Editor (Monaco YAML + Live-PDF-Vorschau + Publish), EINE Instanz, Port 8090.
# Nutzung:  scripts/editor.sh   →  http://localhost:8090
set -euo pipefail
ROOT="$(git rev-parse --show-toplevel)"; cd "$ROOT"
PORT=8090
PREVIEW="$ROOT/.preview"

# vorherige Instanz sauber beenden (keine Zombies)
[ -f "$PREVIEW/dev.pid" ] && kill "$(cat "$PREVIEW/dev.pid")" 2>/dev/null || true
pkill -f "editor_server.py" 2>/dev/null || true
pkill -f "onchange.*Stefan_Waldherr_CV" 2>/dev/null || true
command -v lsof >/dev/null && lsof -ti tcp:"$PORT" 2>/dev/null | xargs kill 2>/dev/null || true
sleep 1

mkdir -p "$PREVIEW"
python3 scripts/editor_server.py "$PORT" &
SERVER=$!
echo "$SERVER" > "$PREVIEW/dev.pid"
trap 'kill $SERVER 2>/dev/null; rm -f "$PREVIEW/dev.pid"' EXIT
echo "▶  CV-Editor: http://localhost:$PORT   (Stop: scripts/stop.sh)"
wait "$SERVER"
