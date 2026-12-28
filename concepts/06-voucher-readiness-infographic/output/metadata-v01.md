# Concept 06 — Metadata and QC (v01)

- Concept: `06-voucher-readiness-infographic` — «آمادگی فروشگاه برای کالابرگ»
- Status: Prototype v01 rendered; pending managerial review. Not published to Instagram.
- Run date: 2026-12-28 (UTC)
- Source: `metasina3/qtaraz-media-lab`, branch `creative/visual-content-v1`; read `AGENTS.md`, `VISUAL_BATCH_HANDOFF.md`, and all files in `concepts/06-voucher-readiness-infographic/`.
- Source folder contained `brief.md`, `prompt.md`, and `output/README.md`. No original `caption.md` existed; a new caption was written to `output/caption-v01.md`. Original brief and prompt were not modified.
- Tools: original HTML/CSS/SVG, Python generator, Node.js Playwright Core, headless Google Chrome 157.0.8103.78. No AI image or video generation was used.
- Typography: Vazirmatn Regular, Medium, Bold and ExtraBold, embedded as base64 in each standalone HTML and SVG file. Font license: SIL Open Font License 1.1. Copyright 2015 The Vazirmatn Project Authors (https://github.com/rastikerdar/vazirmatn).
- Render settings: 1080×1350 CSS pixels, device scale factor 1, RGB PNG, Persian RTL.
- Audio: not applicable; static carousel.

## Exports

| File | Dimensions | Size (bytes) |
|---|---|---:|
| slide-01.png | 1080×1350 | 128984 |
| slide-02.png | 1080×1350 | 125378 |
| slide-03.png | 1080×1350 | 100973 |
| slide-04.png | 1080×1350 | 131737 |
| cover-v01.png | 1080×1350 | 128984 |

`cover-v01.png` is a byte-identical copy of `slide-01.png`, which is the carousel's opening cover.

## Original prompt

Produce four polished 1080×1350 Persian RTL Instagram infographic panels for Iranian shop owners asking about electronic voucher readiness. Use minimal original illustrations of a checklist, generic retail equipment, and an abstract receipt. Make the question on each panel large and explicit. Use a consistent editorial grid, navy/white palette with restrained electric-blue accent. Do not add official governmental or payment marks, unverified answers, eligibility criteria, product UI, card data, or legal claims. Set Persian glyphs correctly in post; follow the brief exactly. Deliver separate PNGs in order, editable source or reproducible layout specification, caption, metadata and QC report.

## Design notes

- Editorial question-led carousel with alternating dark and light slides, 72 px side margins, consistent header and footer, and indicators 1/4 through 4/4.
- Provisional palette: navy #0F1E3A and #0B1528, white #FFFFFF and off-white #F8FAFC, electric blue #2563EB, with lighter tints for secondary illustration details.
- Shared visual system with Concept 05: same palette, Vazirmatn typography, margins, dark opening and closing slides, and footer navigation. Concept 06 is distinguished by its paper-checklist motif, neighborhood storefront, and question-mark illustrations.
- Slide 1: open checklist in front of a generic neighborhood shop with a striped awning and arched doorway.
- Slide 2: generic documents, an open book, and a magnifying glass.
- Slide 3: generic laptop, barcode scanner, and receipt printer. The laptop shows only an abstract code symbol.
- Slide 4: abstract receipt, notebook, and magnifying glass, followed by the closing question.
- QTaraz appears only as plain text. No logo was supplied or created.

## Copy verification

All primary Persian copy matches `brief.md` exactly, including the original colloquial wording and zero-width non-joiners. Only line breaks were added. The rendered HTML text was extracted and compared programmatically against the source copy.

1. قبل از راه‌اندازی کالابرگ در فروشگاهت، این سه سؤال رو بپرس.
2. شرایط پذیرندگی چیه؟ — ضوابط روز و منابع رسمی رو بررسی کن.
3. چه تجهیزات و نرم‌افزاری لازمه؟ — سازگاری و شرایط استفاده رو پیش از تهیه بررسی کن.
4. ثبت و پیگیری تراکنش چطور انجام می‌شه؟ — برای راه‌اندازی، کدوم بخش برات مبهمه؟

Additional text is limited to the series title, section labels, navigation, and the neutral closing label «پرسش شما».

## Visual QC

All five PNG files were opened and visually inspected, including after revisions.

- Persian letters are correctly connected; spelling, punctuation, and right-to-left alignment are correct.
- No clipped text, overlapping text, or awkward headline breaks remain.
- Browser checks confirmed Vazirmatn loaded and found no safe-margin violations, text overflow, or overlaps between the main layout sections.
- All five files were verified as valid 1080×1350 PNG images.
- Vector illustrations are crisp. Main text contrast ratios range from 4.94:1 (blue on off-white) to 17.42:1 (off-white on deep navy); white on electric blue is 5.17:1.
- Revisions after the first render: removed a pencil on slide 1 that obscured the storefront; enlarged the small checklist question marks; repositioned slide 3's scanner so it no longer covers the laptop's code symbol; changed slide 3's headline to a single line to avoid ending a line with «و».

## Compliance verification

- No government seals, official marks, approval badges, or payment-network marks.
- No asserted answers, eligibility criteria, legal claims, prices, statistics, customer testimonials, or transaction outcomes.
- Checklist items are open questions rather than completed approvals.
- No live or fabricated product interface, card data, personal data, or financial information.
- No third-party artwork or logos. All illustrations were drawn for this concept.

## Limitations and failures

- No final render failed. A local editing error temporarily introduced a syntax error into the generator; it was corrected before delivery and did not affect the exported images.
- This is a static prototype for managerial review. It was not previewed inside the Instagram app, where interface cropping or compression may differ.
- The palette is provisional because no approved brand palette or logo was provided.
- The storefront is a stylized illustration, not a photograph of a specific Iranian store.
- The cover intentionally duplicates slide 1.
- Regenerating with `build.py` overwrites direct edits to the generated HTML and SVG files; see the output README for the editing workflow.
