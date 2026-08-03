#!/usr/bin/env bash
# Interner Helper: CV rendern + PDF/HTML ins .preview kopieren.
set -euo pipefail
ROOT="$(git rev-parse --show-toplevel)"
cd "$ROOT"
RENDERCV="rendercv"
command -v "$RENDERCV" >/dev/null 2>&1 || RENDERCV="$HOME/.local/bin/rendercv"
"$RENDERCV" render "src/Stefan_Waldherr_CV.yaml" >/dev/null 2>&1
mkdir -p .preview
cp src/rendercv_output/*.pdf  .preview/CV.pdf
cp src/rendercv_output/*.html .preview/Lebenslauf.html
echo "✓ neu gerendert $(date +%H:%M:%S)"
