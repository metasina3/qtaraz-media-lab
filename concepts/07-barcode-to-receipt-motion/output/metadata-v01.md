# Production Metadata — Concept 07 (`07-barcode-to-receipt-motion`)

- **Concept Title:** از بارکد تا رسید
- **Version:** `v01` (prototype for managerial review — not published)
- **Production Date:** 2026-12-28 (UTC)
- **Medium:** Genuine flat 2D vector motion graphic (vertical 9:16 Instagram Reel)
- **Conceptual Labeling:** Explicitly labeled `نمایش مفهومی` throughout (subtle top-left badge in Scenes 1–4, prominent hero badge in Scene 5 and cover).

## Technical Specifications

### Final Video (`output/video-v01.mp4`)
- **Resolution:** 1080 × 1920 (9:16 vertical)
- **Frame Rate:** 30 fps (600 deterministic frames)
- **Duration:** 20.000 s
- **Video Codec:** H.264 (`libx264`), High Profile, Level 4.1, `yuv420p`, CRF 18, `+faststart`
- **Video Bitrate:** ~1,055 kbps
- **Audio Codec:** AAC-LC, 48 kHz, stereo, ~141 kbps
- **File Size:** 2.87 MiB (3,013,540 bytes; strictly under 14 MB limit)
- **Integrated Loudness (Master Mix):** -15.5 LUFS (LRA 8.5 LU, peak-limited safely below -1.0 dBTP)

### Standalone Voiceover Stem (`output/voiceover-v01.wav`)
- **Format:** Uncompressed WAV, 48 kHz, 16-bit PCM (`pcm_s16le`), mono
- **Duration:** 20.000 s
- **File Size:** 1.83 MiB (1,920,078 bytes; under 3 MB)
- **Integrated Loudness:** -16.5 LUFS (LRA 7.7 LU, high-pass filtered at 75 Hz)
- **Voice Engine & Model:** Microsoft Edge Neural TTS via `edge-tts` — native Persian voice `fa-IR-FaridNeural` (`--rate="-4%"`)

### Standalone SFX Stem (`editable/sfx-v01.wav`)
- **Format:** Uncompressed WAV, 48 kHz, 16-bit PCM, mono, 20.000 s
- **Integrated Loudness:** -29.7 LUFS (~13 LU below voiceover so narration remains effortless to understand)
- **Sound Design:** Original procedural non-musical SFX synthesized in Python/NumPy — soft box landing pop, barcode tag slide, filtered vector transition whooshes, crisp barcode scanner beep (2420 Hz dual-harmonic chirp), three upward-pitched tactile basket landing pops, rhythmic thermal-receipt printer feed ticks, and completion confirmation pop. **No music.**

### Subtitles & Cover
- **Subtitles (`output/subtitles-v01.srt`):** Exact Persian narration synced to millisecond voiceover timestamps; also burned into the video inside the bottom central safe zone using `Vazirmatn-Bold`.
- **Cover (`output/cover-v01.png`):** 1080 × 1920 PNG (665 KB) rendered from the same vector source (`window.renderCover()`) with Persian title, hook subtitle, 3-stage RTL flow illustration, and `نمایش مفهومی` badge.

## Rendering Toolchain & Editable Sources
- **2D Vector Animation Source:** `editable/animation.html` — deterministic `window.renderFrame(t)` timeline combining SVG vector geometry, cubic-bezier/spring easing, dynamic clip-path receipt extrusion, and HTML/CSS RTL Persian typography using `Vazirmatn` (`Regular`, `Medium`, `Bold`, `ExtraBold`).
- **Frame Renderer:** `editable/render.mjs` — headless Google Chrome (`157.0.8103.78`) driven by `playwright-core`, piping 600 lossless 1080×1920 PNG frames directly into `ffmpeg`.
- **Audio Pipeline:** `editable/build_audio.py` — generates the 6 Persian TTS segments, synthesizes all procedural SFX, normalizes stems separately, builds `subtitles-v01.srt`, and mixes `editable/master-audio-v01.wav`.

## Scene & Narration Timing Map

| Scene | Time | Visual Action | On-Screen Copy | Persian Narration (Exact) |
|---|---|---|---|---|
| 1 | 0.0–3.0 s | Kinetic hook reveal; product box drops with spring squash/stretch; generic barcode tag slides out and draws bars in wave order | «یک خرید ساده، چند مرحله داره؟» | `0.15–2.91 s`: «یک خرید ساده از چند مرحله تشکیل می‌شه:» |
| 2 | 3.0–7.0 s | Hero barcode card framed by animated viewfinder brackets; glowing scan beam sweeps down/up highlighting bars; curved Bezier path emits 3 data packets | `مرحله ۰۱` — «شناسایی کالا» | `3.70–4.82 s`: «شناسایی کالا،» |
| 3 | 7.0–11.0 s | Conceptual basket enters; 3 distinct abstract item tiles fly in along parabolic arcs with basket squash, ripple ring, and progress dots | `مرحله ۰۲` — «ثبت اقلام خرید» | `7.45–8.42 s`: «ثبت اقلام،» |
| 4 | 11.0–15.0 s | Minimalist receipt slot with blinking LED extrudes serrated-edge paper; 5 blank geometric line pairs draw right-to-left; checkmark seal pops with radial burst | `مرحله ۰۳` — «ثبت و رسید» | `11.35–12.44 s`: «و صدور رسید.»<br>`13.10–16.93 s`: «وقتی این مراحل منظم باشن، پیگیری خرید هم ساده‌تر می‌شه.» |
| 5 | 15.0–20.0 s | All 3 hero icons assemble into a coherent RTL 3-node retail flow with animated dashed connectors & streaming light pulses; CTA card enters | `نمایش مفهومی`<br>«کدوم مرحله خرید برات مهم‌تره؟» | `17.25–19.57 s`: «شما کدوم مرحله رو مهم‌تر می‌دونید؟» |

## Compliance & QA Checklist
- [x] **Genuine 2D motion graphics:** Independent animated vector objects with cubic-bezier/spring motion paths (not static images with zoom/pan).
- [x] **Palette & Branding:** Provisional navy (`#0F1E3A`), crisp white (`#FFFFFF`/`#F8FAFC`), and restrained electric blue (`#2563EB`). No unauthorized or third-party logos.
- [x] **No Fabricated UI or Claims:** Zero invented QTaraz software UI, zero real prices, card numbers, taxes, payment outcomes, statistics, or customer quotes. All barcode/item/receipt rows use pure blank geometric placeholders.
- [x] **Safe Margins:** All headlines, badges, 3-node flow, CTA card, and subtitles verified inside Instagram Reels central safe zone (`x: 110..970`, `y: 260..1520`).
- [x] **Typography:** Connected Persian RTL glyphs rendered via `Vazirmatn` with proper Persian numerals (`۰۱`, `۰۲`, `۰۳`).
- [x] **Audio Separation:** Clean standalone voiceover-only WAV (`output/voiceover-v01.wav`) kept separate from procedural SFX (`editable/sfx-v01.wav`).
- [x] **Not Published:** Prototype asset only, pending managerial review.

## Honest Limitations & Notes
- Narration uses Microsoft's neural Persian TTS (`fa-IR-FaridNeural`) rather than a live human studio recording; phrasing was segmented into 6 natural clauses to keep scene synchronization tight while preserving natural Persian intonation.
- The visual palette (navy/white/electric blue) and typography (`Vazirmatn`) remain provisional pending final approved QTaraz brand guidelines and logo assets.
