# Editable sources — Concept 05

## Rebuild from the design specification

```sh
cd editable
node render.js
```

This reads `design-spec.json`, regenerates the four HTML slides, exports the four slide PNGs and the cover to `../output/`, and exports the four diagram SVGs. It also writes `render-check.json`.

Edit `design-spec.json` to change copy, labels, palette, margins, or diagram positions. Diagram geometry and CSS typography are defined in `render.js`.

## Edit an individual slide directly

Edit `slide-01.html`, `slide-02.html`, `slide-03.html`, or `slide-04.html`, then run:

```sh
node render.js --existing
```

This exports the existing HTML files without regenerating them. Running `node render.js` without this flag overwrites the HTML files from the specification and render script. The SVG diagram files are exported snapshots; edit the corresponding inline SVG in the HTML, or edit `render.js`, for persistent changes.

## Requirements

- Node.js and Playwright or Playwright Core.
- Google Chrome or Chromium. Set `CHROME_PATH` to use a specific browser, and `PLAYWRIGHT_MODULE` to specify the Playwright module location if it cannot be resolved automatically.
- Vazirmatn fonts are bundled in `fonts/` and embedded in the generated HTML and SVG files. `VAZIRMATN_DIR` can point to another font directory.

Rendering works offline.
