# Concept 05 — فروش، سود، نقدینگی — Metadata v01

- Status: Prototype v01 rendered; pending managerial review. Not published to Instagram.
- Run date: 2026-12-28 (UTC).
- Source: `metasina3/qtaraz-media-lab`, branch `creative/visual-content-v1`, `AGENTS.md`, `VISUAL_BATCH_HANDOFF.md`, and `concepts/05-retail-finance-infographic/` (`brief.md`, `prompt.md`, `output/README.md`). No original `caption.md` existed in that directory.
- Tools: HTML/CSS and original inline SVG, rendered with Playwright and headless Google Chrome 157.0.8103.78 on Node.js v24.24.0. Device scale factor 1.
- Export: five RGB PNG files, each 1080×1350 (4:5). `cover-v01.png` is an identical copy of `slide-01.png`.
- AI image or video generation: none used. All illustrations, icons, and diagrams were drawn specifically for this carousel.
- Audio: not applicable; static carousel.

## Files

| File | Dimensions | Size (bytes) | SHA-256 |
|---|---|---:|---|
| slide-01.png | 1080×1350 | 129070 | 02366e5eceabadbeb5d4dd94fd2efa8acd87dea04b578950123fe15f78cf6679 |
| slide-02.png | 1080×1350 | 114925 | 82fd14f65985ed2992a0d3aecb42482b930f1366da8b0bb53917ab5ec8381dfa |
| slide-03.png | 1080×1350 | 76406 | fb621dcbe7383a07782ed75881547546a595bcfa72be182c74c1ad7ecb22f72d |
| slide-04.png | 1080×1350 | 128242 | 7009ade902f610f1d6ba99cb6fc128b31071e0997c722199145cd37e5fdb1a21 |
| cover-v01.png | 1080×1350 | 129070 | 02366e5eceabadbeb5d4dd94fd2efa8acd87dea04b578950123fe15f78cf6679 |

## Prompt and design notes

The original prompt is preserved in `../editable/source-prompt.md`, and the original brief in `../editable/source-brief.md`. The repository's original brief and prompt were not modified.

Original prompt:

> Design a four-slide 1080×1350 Persian RTL Instagram infographic carousel for QTaraz's retail education. Create a cohesive editorial system with navy, white, restrained electric-blue accents, ample margins, clear numeric-free diagrams, visual hierarchy, typography with correct connected Persian letters. Translate no copy: use the exact Persian brief and verify it after rendering. Use icons and visual comparisons that explain the distinction between sales, profit and liquidity. No stock-photo collage, no financial claims, no percentages, no fake app screen, no logos unless actually supplied and authorized. Deliver four separately numbered PNG images plus editable design source or a reproducible layout spec, caption, metadata and QC report. This is a draft, not a financial guarantee.

Slide sequence:

1. Dark navy cover with the question «فروش بالا همیشه یعنی سود بالا؟», a fan of sales receipts, and a comparison of incoming money and remaining money.
2. Off-white sales slide: arrows from goods sales and services sales enter a physical cash register.
3. Off-white profit slide: RTL subtraction equation, revenue − expenses = profit, reinforced by a qualitative waterfall diagram.
4. Dark navy liquidity slide: wallet with available cash, a comparison between profit and liquidity, and the closing question with the three topics.

Supplementary text is limited to the series title, diagram labels, page counters, a swipe cue, the label «نمودار مفهومی», and the three topic choices under the final question. The main brief copy is unchanged, including its colloquial wording.

## Typography, palette, and grid

- Font: local Vazirmatn, embedded as base64 in every HTML and SVG source. Weights used: Medium 500, Bold 700, ExtraBold 800. Regular 400 is also bundled. Persian RTL with no added letter spacing.
- Cover headline: 100 px ExtraBold. Inner titles: 96 px ExtraBold. Body: 36 px Medium.
- Palette: deep navy #0B1528, navy #0F1E3A, white #FFFFFF, off-white #F8FAFC, electric blue #2563EB. Supporting tints and neutrals include #93C5FD, #BFDBFE, #E8EFFD, #475569, #CBD5E1, #DCE3ED, and #E8EDF3. Palette is provisional; no approved brand assets were supplied.
- Grid: 72 px left and right margins, 936 px content width, 32 px panel corners. Header and footer positions are identical across all four slides.
- Pagination: four dots in the footer, progressing right to left, plus a Persian counter in the header.

## Quality control

- All five exported PNGs were opened and visually inspected: slide-01, slide-02, slide-03, slide-04, and cover-v01.
- Persian letters are connected and read right to left. Final images show no clipped text, overlapping text, or awkward breaks.
- Main titles, body copy, and CTA were checked programmatically against the brief and the rendered DOM; all match exactly.
- Automated layout checks in `../editable/render-check.json` report no text outside the safe area, no text overflow, and no overlap between major sections on any slide.
- Measured contrast: white on deep navy 18.23:1; light blue #93C5FD on deep navy 10.11:1; slate #475569 on off-white 7.24:1; white on electric blue 5.17:1.
- No logos, software interfaces, prices, financial statistics, percentages, testimonials, or third-party artwork appear. Only pagination uses numbers.
- Re-exporting the existing HTML with `node render.js --existing` produced an identical cover/slide-01 image.

### Corrections during production

- Reduced the cover headline from 108 px to 100 px because the second line extended beyond the left margin.
- Compacted the inner headings to fix the slide 3 body text being covered by its diagram, and increased spacing on slide 4.
- Redesigned the cover comparison as full-width horizontal rows with single-line labels.
- Removed partially hidden lettering from the cover's background receipt.
- Adjusted the sales arrows so both point directly into the cash register, and kept the register receipt properly seated.
- Repositioned the liquidity label so it does not crowd the wallet clasp.

## Limitations

- This is a simplified educational draft, not financial or accounting advice. Diagram proportions are illustrative and do not represent measured data; each slide is labeled «نمودار مفهومی».
- The profit diagram illustrates the simple case in which revenue exceeds expenses; it does not depict a loss.
- The illustrations are generic retail objects rather than photographs of a specifically Iranian store.
- No approved logo or final brand palette was provided, so the provisional palette and no logo were used.
- The source directory contained no caption; `caption-v01.md` is a newly drafted caption assembled from the brief.
- No final render failed. Earlier layout defects were corrected as listed above.
- Managerial review and a preview within the Instagram app have not yet taken place.
