# Production Metadata — Concept 08 (v01)

- **Concept ID:** `08-connected-retail-motion`
- **Title:** «مدیریت یکپارچه فروشگاه» — «یک فروشگاه؛ یک تصویر از جریان کار»
- **Medium:** Genuine 3D / Isometric Motion-Graphics Reel (Vertical 9:16)
- **Version:** `v01` (Draft prototype for managerial review — **NOT published to Instagram**)
- **Run Date:** 2026-12-28 (UTC)

## Deliverables

| File | Specs / Size | Notes |
|---|---|---|
| `output/video-v01.mp4` | 1080×1920, 30 fps, 24.000 s (720 frames), H.264 High `yuv420p` `+faststart`, AAC LC 48 kHz stereo 192 kbps — **9.19 MB** (9,633,914 bytes) | Final mixed 3D isometric motion graphic with Persian narration, synced subtitles, and non-musical SFX |
| `output/voiceover-v01.wav` | 48 kHz mono 16-bit PCM WAV, 24.000 s — **2.20 MB** (2,304,078 bytes) | Standalone voiceover-only track (separate from SFX), normalized to -16.02 LUFS |
| `output/subtitles-v01.srt` | UTF-8 SRT, 5 Persian cues — **454 bytes** | Exact Persian RTL subtitles synced to narration timings |
| `output/cover-v01.png` | 1080×1920 PNG — **629 KB** | Clean 3D isometric cover keyframe with Persian title and «نمایش مفهومی» badge |
| `editable/scene.html` | Three.js WebGL 3D scene + deterministic `window.renderFrame(t)` + Vazirmatn RTL overlay | Complete editable 3D scene source |
| `editable/render_frames.mjs` | Node.js / Playwright-Core deterministic frame renderer + FFmpeg encoder | Reproduces `cover-v01.png` and 720-frame `video-v01.mp4` |
| `editable/generate_voiceover.py` | Python `edge-tts` + FFmpeg loudnorm pipeline | Reproduces `voiceover-v01.wav` and `subtitles-v01.srt` |
| `editable/generate_sfx.py` | Python NumPy procedural non-musical SFX synthesizer + master mixer | Reproduces `sfx_bed.wav` and `audio_master.wav` |
| `editable/package.json` | Node.js dependency manifest (`three`, `playwright-core`) | Reproducible project metadata |

## 3D Scene & Rendering Pipeline

- **3D Engine:** Three.js (`three@0.174+` WebGL ES module) rendered deterministically frame-by-frame at 1080×1920 via headless Google Chrome (`playwright-core`, ANGLE SwiftShader WebGL) stepping `window.renderFrame(f / 30)` across all 720 frames and piping lossless PNG frames directly to FFmpeg 7.1.6.
- **Visual System:** Provisional restrained QTaraz palette — deep navy (`#0F1E3A`), crisp architectural white (`#FFFFFF` / `#F4F7FB`), controlled electric-blue (`#2563EB` / `#60A5FA`) accents, and grounded warm-neutral editorial cardboard/wood tones. Soft studio lighting with 2048×2048 `PCFSoftShadowMap`, ACES Filmic tone mapping, and subtle isometric grid floor.
- **Sculpted 3D Modules:**
  1. **قفسه («کالا»):** 3-tier retail gondola shelf stocked with 15+ unbranded 3D boxes, bottles, and jars plus a front display crate.
  2. **انبار («موجودی»):** Slatted pallet with 5 stacked corrugated cartons, modeled tape strips, abstract label blocks, and scanner dock.
  3. **صندوق («فروش»):** L-shaped retail checkout counter with blank dark-matte unbranded terminal (no UI), receipt printer, and shopping basket.
  4. **سند گزارش («گزارش»):** Angled sculptural report folio with 4 gently animated 3D geometric bars and a 3D donut ring (no numbers or fake UI).
  5. **Shop Shell & Conduits:** Cutaway architectural store shell (Acts 1 & 4), central geometric hub prism, 8 progressive-draw 3D quadratic-Bezier spline conduits with traveling light orbs (Acts 2 & 3).
- **Typography:** `Vazirmatn` (`Regular`, `Medium`, `Bold`, `ExtraBold`) with native RTL Persian shaping inside Instagram Reels safe margins (`x: 110..970`, `y: 260..1520`).

## Visual Correction — 2026-12-28 (UTC)

- **Cause:** Two decorative blue-and-white glass cards appeared during the closing reassembly and intersected the shop walls, extending beyond the left and right sides. The previous camera also cropped the shop and modules at the left and right edges.
- **Fix:** Removed both decorative cards. The shop shell now fades in and out smoothly during separation and reassembly.
- **Camera:** Smooth 3D orbit of ±9° around the 45° isometric azimuth (36° to 54°), with subtle elevation changes and zoom progression. Deterministic framing keeps all four modules and the unified shop centered within the vertical canvas.
- **Preserved assets:** The standalone voiceover WAV, subtitle SRT, master audio mix, and cover are unchanged. The encoded AAC audio stream is identical to the previous render.
- **Verification:** Full video decode completed without errors. Projected 3D geometry bounds were checked across all 720 frames for edge clipping.
- **Video SHA-256:** `f6a1b3a48c9fca2fd469144f2016d2bc1d9071336d0f4f9c8337bb8a08364e5e`
- **Previous video SHA-256:** `a28374828988cf538a31b2d779c4900cba551be27235b9d8f30fb1187dc4da6b`

## Audio, Narration & Loudness

- **Voiceover Engine & Model:** Microsoft Edge Neural TTS (`edge-tts 7.4.3`), native Persian neural voice **`fa-IR-FaridNeural`** at `rate=-6%`, `pitch=+0Hz`.
- **Exact Persian Script Recorded:**
  «کالا، موجودی، فروش و گزارش؛ هر کدوم بخشی از مدیریت روزانه فروشگاهه. وقتی اطلاعات منظم و هماهنگ باشه، دید بهتری از کسب‌وکار پیدا می‌کنیم. اولویت شما کدوم بخشه؟»
- **Sound Design:** 100% original procedural **non-musical** sound effects (filtered studio room air, spatial whooshes for shop unfold/reassemble, soft tactile placement ticks, and high-frequency conduit-draw sweeps). **No music, no melodies, no copyrighted audio.**
- **Measured Loudness (EBU R128 / ITU-R BS.1770):**
  - Standalone `voiceover-v01.wav`: **-16.02 LUFS**, True Peak **-1.50 dBTP**, LRA **9.00 LU** (`mean_volume: -18.4 dB`, `max_volume: -1.5 dB`).
  - Standalone SFX bed (`work/sfx_bed.wav`): **-31.27 LUFS**, True Peak **-11.03 dBTP**.
  - Final Mixed MP4 (`output/video-v01.mp4`): **-16.04 LUFS**, True Peak **-3.45 dBTP**, LRA **8.10 LU**.

## Compliance & QA Verification

- [x] **9:16 Vertical 1080×1920, 30 fps, exact 24.000 s, H.264 High `yuv420p` `+faststart`, < 14 MB** (9.19 MB).
- [x] **Genuine 3D / isometric motion graphics** — continuous 3D camera orbit, unfolding pedestals, drawing 3D conduits, traveling light orbs, and reassembling shop shell across 720 frames (not static images with zoom).
- [x] **Strong visual hook in first 2 seconds** — miniature retail shop rises smoothly with clear hook question «همه بخش‌های فروشگاهت تصویر یکسانی دارن؟».
- [x] **No fabricated software UI, no prices/statistics, no unauthorized logo, no unverified integration or feature claims.**
- [x] **Conceptual visualization explicitly labeled** with «نمایش مفهومی» badge from 9.2 s through 24.0 s and on `cover-v01.png`.
- [x] **Visual QA completed** on the corrected render across 6 keyframes extracted from `output/video-v01.mp4` (`2.0s, 8.0s, 14.0s, 17.5s, 20.0s, 23.0s`), plus contact sheets sampled once per second across the full video.
- [x] **Draft only** — not published to Instagram.

## Honest Limitations & Notes

- **Neural TTS vs. Human Studio VO:** Narration was synthesized with Microsoft's native Persian neural voice (`fa-IR-FaridNeural`), which delivers clear, natural Persian pronunciation and phrasing; a human Persian voice actor can optionally drop in a studio recording by replacing `output/voiceover-v01.wav` and re-running the mix/mux step if desired for final broadcast.
- **Branding:** Provisional navy/white/electric-blue palette used with no logo, per `VISUAL_BATCH_HANDOFF.md`, pending official approved brand kit.
- **Software Rendering:** Rendered via headless Chrome SwiftShader WebGL for 100% deterministic frame stepping without GPU hardware dependency.
