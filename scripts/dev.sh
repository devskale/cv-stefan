#!/usr/bin/env bash
# Lokaler Dev-Preview: theme-getreues PDF, EINE Instanz, fester Port 8090.
# Startet/ersetzt automatisch eine vorherige Instanz (keine Zombies).
# Nutzung:  scripts/dev.sh   →  http://localhost:8090    (Stop: Ctrl+C oder scripts/stop.sh)
set -euo pipefail
ROOT="$(git rev-parse --show-toplevel)"
cd "$ROOT"
PORT=8090
PREVIEW="$ROOT/.preview"
PIDFILE="$PREVIEW/dev.pid"

# --- vorherige Instanz sauber beenden ---
[ -f "$PIDFILE" ] && kill "$(cat "$PIDFILE")" 2>/dev/null || true
pkill -f "onchange.*Stefan_Waldherr_CV" 2>/dev/null || true
command -v lsof >/dev/null && lsof -ti tcp:"$PORT" 2>/dev/null | xargs kill 2>/dev/null || true
sleep 1

mkdir -p "$PREVIEW"
chmod +x scripts/_preview.sh
./scripts/_preview.sh

# Landing-Seite: PDF (theme-getreu) + Link zur HTML-Inhaltsversion
cat > "$PREVIEW/index.html" <<'HTML'
<!doctype html><html lang="de"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Lebenslauf – Vorschau</title>
<style>
  html,body{margin:0;height:100%;background:#525659;font-family:system-ui,sans-serif}
  .bar{position:fixed;top:0;left:0;right:0;height:30px;display:flex;align-items:center;justify-content:center;gap:14px;background:#222;color:#eee;font-size:13px;z-index:9}
  .bar a{color:#9cf}
  .embed{position:fixed;inset:30px 0 0}
  embed{width:100%;height:100%;border:0;display:block;background:#525659}
</style></head>
<body>
  <div class="bar">📄 PDF-Vorschau (theme-getreu) · <a href="Lebenslauf.html">HTML-Inhaltsversion</a></div>
  <div class="embed"><embed id="pdf" type="application/pdf"></embed></div>
  <script>document.getElementById('pdf').src='CV.pdf?t='+Date.now();</script>
</body></html>
HTML

echo "▶  http://localhost:$PORT   (theme-getreue PDF · EINE Instanz · Stop: Ctrl+C)"
npx --yes onchange "src/Stefan_Waldherr_CV.yaml" "src/markdown/" -- ./scripts/_preview.sh &
WATCH=$!
npx --yes live-server --port="$PORT" "$PREVIEW" &
SERVER=$!
echo "$SERVER" > "$PIDFILE"
trap 'kill $WATCH $SERVER 2>/dev/null; rm -f "$PIDFILE"' EXIT
wait "$SERVER"
