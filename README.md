# cv-stefan — Lebenslauf Ing. Stefan Waldherr

Öffentliche Lebenslauf-Seite (GitHub Pages) **und** Dev-Repo zugleich.
`index.html` am Root ist gleichzeitig Quelle und ausgelieferte Datei.

 🔗 **Live:** https://devskale.github.io/cv-stefan/
 📄 [PDF](Stefan-Waldherr-Lebenslauf.pdf) · [DOCX](Stefan-Waldherr-Lebenslauf.docx)

## Struktur

```
cv-stefan/
├── index.html                       # EDIT HIER — wird direkt ausgeliefert
├── Stefan-Waldherr-Lebenslauf.pdf   # generiert (publish.sh)
├── Stefan-Waldherr-Lebenslauf.docx  # generiert (publish.sh)
├── scripts/
│   ├── dev.sh                       # lokaler Preview-Server (Auto-Reload)
│   └── publish.sh                   # PDF+DOCX bauen, commit, push -> live
└── private/                         # lokale Notizen/Referenzen – NICHT committed (gitignored)
```

## Lokal entwickeln

```bash
# 1) auschecken
git clone git@github.com:devskale/cv-stefan.git
cd cv-stefan

# 2) Preview mit Auto-Reload
./scripts/dev.sh                 # -> http://localhost:8090

# 3) index.html editieren -> Browser refresht automatisch

# 4) fertig? bauen + veröffentlichen
./scripts/publish.sh             # -> ~10s später live
```

## Voraussetzungen

- `git` + SSH-Key für GitHub
- `pandoc` (HTML→DOCX)
- Google Chrome (headless PDF)
- Node/npx für `dev.sh` (live-server)

## Private Notizen / Referenzen

Private Docs (Notizen, Leitfaden, Zeugnisse) liegen lokal im Ordner `private/`,
der via `.gitignore` (**nicht** im public Repo) gehalten wird.
So sind Referenzdokumente beim Entwickeln griffbereit, werden aber nie gepublished.

```bash
mkdir -p private        # bleibt lokal, nicht committed
```

## Später: Custom Domain

- **`cv.skale.dev`** → CNAME auf `devskale.github.io`, dann
  `gh api -X PUT repos/devskale/cv-stefan/pages -f cname=cv.skale.dev`
