#!/usr/bin/env bash
# Baut index.html aus src/lebenslauf.md (kein Git, kein PDF) – für Dev-Loop.
set -euo pipefail
ROOT="$(git rev-parse --show-toplevel)"
cd "$ROOT"
pandoc src/lebenslauf.md -o index.html --template=src/template.html --standalone
echo "✓ index.html gebaut"
