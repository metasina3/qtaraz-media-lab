# Concept 06 — آمادگی فروشگاه برای کالابرگ

Four-slide Persian RTL educational infographic carousel. Prototype v01, pending managerial review. Do not publish to Instagram.

## Output files

| File | Description |
|---|---|
| [slide-01.png](slide-01.png) | Slide 1/4 — introduction, 1080×1350 |
| [slide-02.png](slide-02.png) | Slide 2/4 — acceptance conditions, 1080×1350 |
| [slide-03.png](slide-03.png) | Slide 3/4 — equipment and software, 1080×1350 |
| [slide-04.png](slide-04.png) | Slide 4/4 — recording and following up transactions, with closing CTA, 1080×1350 |
| [cover-v01.png](cover-v01.png) | Cover, identical to slide 1, 1080×1350 |
| [caption-v01.md](caption-v01.md) | Draft Persian caption |
| [metadata-v01.md](metadata-v01.md) | Production metadata, original prompt, compliance checks, QC and limitations |
| [README.md](README.md) | This index |

## Editable sources

- [../editable/design-spec.json](../editable/design-spec.json) — structured copy, palette, slide order, original prompt and source reference.
- [../editable/build.py](../editable/build.py) — generates standalone HTML slides and SVG illustrations, including the CSS and vector artwork.
- [../editable/render.cjs](../editable/render.cjs) — renders the existing HTML files to PNG and runs layout checks.
- `../editable/slide-01.html` through `../editable/slide-04.html` — standalone editable slides with embedded Vazirmatn fonts.
- `../editable/illustrations/` — standalone SVG illustrations: `checklist.svg`, `sources.svg`, `equipment.svg`, and `receipt.svg`. These are separate exports; edit the inline SVG in the corresponding HTML file, or edit `build.py`, to change a rendered slide.

## Re-export

From the concept directory:

```sh
# Rebuild from design-spec.json and build.py, then export all PNGs
node editable/render.cjs --build

# Export only the current HTML files, preserving direct HTML edits
node editable/render.cjs
```

Requirements: Python 3, Node.js, Playwright or Playwright Core, and Chrome/Chromium. Set `CHROME_PATH` if the browser is not in a standard location. Set `QTARAZ_FONT_DIR` to use a specific Vazirmatn font directory; otherwise the generator searches local font directories and falls back to the fonts embedded in the existing HTML.

Optional: set `QTARAZ_QA_REPORT=/tmp/qtaraz-06-qa.json` to save the browser layout report.

Preserve this version when creating later revisions; save new versions separately.
