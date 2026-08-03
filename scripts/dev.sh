#!/usr/bin/env bash
# Lokaler Dev-Preview: RenderCV → HTML, bei YAML-Änderung neu rendern + Live-Reload.
# Nutzung:  scripts/dev.sh
set -euo pipefail
ROOT="$(git rev-parse --show-toplevel)"
cd "$ROOT"

# rendercv finden (uv tool install -> ~/.local/bin)
RENDERCV="rendercv"
command -v "$RENDERCV" >/dev/null 2>&1 || RENDERCV="$HOME/.local/bin/rendercv"

YAML="src/Stefan_Waldherr_CV.yaml"
PREVIEW="$ROOT/.preview"

render_once() {
  "$RENDERCV" render "$YAML" >/dev/null 2>&1
  cp src/rendercv_output/*.html "$PREVIEW/index.html"
}

mkdir -p "$PREVIEW"
render_once
echo "▶  http://localhost:8090   (YAML ändern → Auto-Render + Reload · Ctrl+C Stop)"

npx --yes onchange "src/*.yaml" -- sh -c \
  "\"$RENDERCV\" render \"$ROOT/$YAML\" >/dev/null 2>&1 && cp \"$ROOT\"/src/rendercv_output/*.html \"$PREVIEW/index.html\"" &
WATCH=$!
trap 'kill $WATCH 2>/dev/null' EXIT

npx --yes live-server --port=8090 "$PREVIEW"
