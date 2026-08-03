# cv-stefan — Lebenslauf Ing. Stefan Waldherr

CV als **YAML**, gerendert mit **[RenderCV](https://rendercv.com)** (Typst-Engine).
Auf jeden `git push` baut eine GitHub Action PDF + HTML und deployed zur Live-Site.

 🔗 **Live:** https://devskale.github.io/cv-stefan/
 📄 **PDF:** https://devskale.github.io/cv-stefan/Stefan-Waldherr-Lebenslauf.pdf

## Struktur

```
cv-stefan/
├── src/
│   └── Stefan_Waldherr_CV.yaml     # ← HIER den CV-Inhalt pflegen (YAML)
├── requirements.txt                # rendercv[full]
├── .github/workflows/rendercv.yml  # baut + deployt bei push
└── scripts/dev.sh                  # lokaler Preview mit Auto-Reload
```

`rendercv_output/`, `.preview/`, `_site/` werden generiert und sind gitignored.

## Lokal entwickeln

```bash
pip install -r requirements.txt        # bzw. uv tool install "rendercv[full]"
./scripts/dev.sh                       # → http://localhost:8090
# src/Stefan_Waldherr_CV.yaml editieren → Browser refresht automatisch
```

## Veröffentlichen

```bash
git add src/Stefan_Waldherr_CV.yaml
git commit -m "cv: ..."
git push                               # → Action baut & deployt automatisch
```

## Hinweise

- **Theme:** aktuell `classic` (in `src/Stefan_Waldherr_CV.yaml` unter `design:`).
  Alternativen: classic, sb2nov, engineeringresumes, moderncv, engineeringclassic, harvard, ink, opal, ember.
- **PDF** = das premium/theme-getreue Artefakt; die **Live-HTML** ist inhaltsgetreu (GitHub-Markdown-Styling).
- Private Notizen/Referenzen liegen lokal in `private/` (gitignored), nicht im Repo.
