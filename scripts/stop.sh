#!/usr/bin/env bash
# Stoppt den Dev-Server (Port 8090) sauber.
set -euo pipefail
ROOT="$(git rev-parse --show-toplevel)"; cd "$ROOT"
PREVIEW="$ROOT/.preview"
[ -f "$PREVIEW/dev.pid" ] && kill "$(cat "$PREVIEW/dev.pid")" 2>/dev/null || true
pkill -f "onchange.*Stefan_Waldherr_CV" 2>/dev/null || true
pkill -f "editor_server.py" 2>/dev/null || true
command -v lsof >/dev/null && lsof -ti tcp:8090 2>/dev/null | xargs kill 2>/dev/null || true
rm -f "$PREVIEW/dev.pid"
echo "✓ Dev-Server gestoppt"
