#!/usr/bin/env python3
"""Minimaler Web-Editor für die RenderCV-YAML: editieren + Live-PDF-Vorschau + Publish."""
import datetime
import json
import os
import pathlib
import shutil
import subprocess
import sys
import urllib.parse
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

ROOT = pathlib.Path(__file__).resolve().parents[1]
YAML = ROOT / "src" / "Stefan_Waldherr_CV.yaml"
OUT = ROOT / "src" / "rendercv_output"
PREVIEW = ROOT / ".preview"
EDITOR = pathlib.Path(__file__).resolve().parent / "editor.html"
PORT = int(sys.argv[1]) if len(sys.argv) > 1 else 8090


def rendercv_bin() -> str:
    cands = ["rendercv", str(pathlib.Path.home() / ".local/bin/rendercv")]
    for c in cands:
        try:
            subprocess.run([c, "--version"], capture_output=True, check=True)
            return c
        except Exception:
            continue
    return cands[0]


RC = rendercv_bin()


def run(cmd):
    return subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True)


class H(BaseHTTPRequestHandler):
    def log_message(self, *a):
        pass

    def _json(self, code, obj):
        b = json.dumps(obj).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(b)))
        self.end_headers()
        self.wfile.write(b)

    def _bytes(self, code, data, ctype):
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        p = urllib.parse.urlparse(self.path).path
        if p == "/":
            self._bytes(200, EDITOR.read_bytes(), "text/html; charset=utf-8")
            return
        if p == "/api/cv":
            self._bytes(200, YAML.read_bytes(), "text/plain; charset=utf-8")
            return
        if p == "/api/cv-meta":
            self._json(200, {"mtime": YAML.stat().st_mtime})
            return
        if p.startswith("/preview/"):
            f = PREVIEW / p.split("/preview/", 1)[1]
            if f.exists():
                self._bytes(200, f.read_bytes(), "application/pdf")
                return
            self._json(404, {"error": "not found"})
            return
        self._json(404, {"error": "?"})

    def do_POST(self):
        p = urllib.parse.urlparse(self.path).path
        length = int(self.headers.get("Content-Length", 0))
        body = self.rfile.read(length).decode("utf-8") if length else ""
        if p == "/api/cv":
            loaded = self.headers.get("X-Loaded-Mtime")
            disk = YAML.stat().st_mtime
            if loaded and float(loaded) != disk:
                self._json(200, {"ok": False, "stale": True, "mtime": disk})
                return
            YAML.write_text(body, encoding="utf-8")
            self._json(200, {"ok": True, "mtime": disk})
            return
        if p == "/api/render":
            r = run([RC, "render", str(YAML)])
            if r.returncode != 0:
                self._json(200, {"ok": False, "error": (r.stderr or r.stdout)[-400:]})
                return
            pdfs = sorted(OUT.glob("*.pdf"), key=lambda f: f.stat().st_mtime, reverse=True)
            if not pdfs:
                self._json(200, {"ok": False, "error": "kein PDF erzeugt"})
                return
            PREVIEW.mkdir(exist_ok=True)
            shutil.copy(pdfs[0], PREVIEW / "CV.pdf")
            self._json(200, {"ok": True})
            return
        if p == "/api/publish":
            run(["git", "add", "-A"])
            if run(["git", "diff", "--cached", "--quiet"]).returncode != 0:
                run(["git", "commit", "-m",
                     f"cv: web-editor update {datetime.datetime.now():%Y-%m-%d_%H:%M}"])
            r = run(["git", "push"])
            if r.returncode != 0:
                self._json(200, {"ok": False, "error": (r.stderr or r.stdout)[-400:]})
                return
            self._json(200, {"ok": True})
            return
        self._json(404, {"error": "?"})


if __name__ == "__main__":
    PREVIEW.mkdir(exist_ok=True)
    print(f"▶ CV-Editor: http://localhost:{PORT}")
    ThreadingHTTPServer(("127.0.0.1", PORT), H).serve_forever()
