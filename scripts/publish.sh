#!/usr/bin/env bash
# Baut PDF (Chrome headless) + DOCX (pandoc) aus index.html,
# committet und pusht -> GitHub Pages auto-deploy.
set -euo pipefail
ROOT="$(git rev-parse --show-toplevel)"
cd "$ROOT"

PDF="Stefan-Waldherr-Lebenslauf.pdf"
DOCX="Stefan-Waldherr-Lebenslauf.docx"
CHROME="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"

echo "▶ 1/3  PDF bauen (Chrome headless) …"
"$CHROME" --headless=new --disable-gpu --no-pdf-header-footer \
  --print-to-pdf="$ROOT/$PDF" "file://$ROOT/index.html" >/dev/null 2>&1 || \
"$CHROME" --headless --disable-gpu \
  --print-to-pdf="$ROOT/$PDF" "file://$ROOT/index.html" >/dev/null 2>&1
echo "     → $PDF"

echo "▶ 2/3  DOCX bauen (pandoc) …"
pandoc "$ROOT/index.html" -o "$ROOT/$DOCX" 2>/dev/null
echo "     → $DOCX"

echo "▶ 3/3  Commit & Push …"
git add -A
git commit -m "rebuild CV $(date +%Y-%m-%d_%H:%M)" >/dev/null && git push || echo "     nichts Neues zu pushen"

echo ""
echo "✅ Live: https://devskale.github.io/cv-stefan/"
echo "   PDF : https://devskale.github.io/cv-stefan/$PDF"
echo "   DOCX: https://devskale.github.io/cv-stefan/$DOCX"
