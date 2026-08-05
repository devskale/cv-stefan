#!/usr/bin/env bash
# Baut den Lebenslauf als DOCX: rendercv (Markdown) + eigenes python-docx Layout.
# Nutzung:  ./scripts/docx.sh   →  src/rendercv_output/Stefan_Waldherr_Lebenslauf.docx
set -euo pipefail
ROOT="$(git rev-parse --show-toplevel)"
cd "$ROOT"

echo "▶  Rendere YAML → DOCX ..."
python3 scripts/build_docx.py

OUT="src/rendercv_output/Stefan_Waldherr_Lebenslauf.docx"
echo "✓ Fertig: $OUT"
echo ""
echo "Öffnen:  open \"$OUT\""
