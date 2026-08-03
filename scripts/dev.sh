#!/usr/bin/env bash
# Lokaler Dev-Server mit Auto-Reload (live-server via npx).
# Nutzung:  scripts/dev.sh [PORT]
set -euo pipefail
ROOT="$(git rev-parse --show-toplevel)"
cd "$ROOT"
PORT="${1:-8090}"
echo "▶  http://localhost:$PORT   (Auto-Reload · Ctrl+C zum Stoppen)"
exec npx --yes live-server --port="$PORT"
