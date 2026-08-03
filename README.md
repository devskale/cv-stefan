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
└── private/                         # (Symlink) private Notizen – NICHT committed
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

Private Docs (Notizen, Leitfaden, Zeugnisse) liegen **nicht** in diesem public Repo,
sondern im privaten `configs`-Repo unter `~/configs/cv-stefan/`.
Für bequemen Zugriff beim Entwickeln: Symlink `private/` (in `.gitignore`).

```bash
ln -s ~/configs/cv-stefan private
```

## Später: Custom Domain

- **`cv.skale.dev`** → CNAME auf `devskale.github.io`, dann
  `gh api -X PUT repos/devskale/cv-stefan/pages -f cname=cv.skale.dev`
