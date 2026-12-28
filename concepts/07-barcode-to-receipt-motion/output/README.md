# Concept 07 Outputs — از بارکد تا رسید

Prototype `v01` rendered and self-QA verified (pending managerial review; not published to Instagram).

## Delivered Files (`output/`)
- `video-v01.mp4` — Final 20.0 s vertical 9:16 (1080×1920, 30 fps, H.264/AAC, 2.9 MB) 2D motion graphic with Persian narration, burned-in subtitles, and subtle original non-musical SFX.
- `voiceover-v01.wav` — Standalone voiceover-only stem (48 kHz, 16-bit PCM mono, 1.9 MB, -16.5 LUFS, `fa-IR-FaridNeural`).
- `subtitles-v01.srt` — Time-synced Persian subtitles matching the exact narration script.
- `cover-v01.png` — 1080×1920 clean vertical title cover.
- `metadata-v01.md` — Full technical specifications, toolchain, timing map, compliance checklist, and honest limitations.

## Editable Project Files (`../editable/`)
- `animation.html` — Complete editable HTML5/SVG/JS 2D vector motion timeline (`window.renderFrame(t)` & `window.renderCover()`).
- `render.mjs` — Deterministic frame-by-frame Playwright + Chrome + FFmpeg render script.
- `build_audio.py` — Reproducible Persian TTS, procedural SFX synthesis, loudness normalization, and SRT generation script.
- `sfx-v01.wav` — Standalone procedural SFX stem (-29.7 LUFS, no music).
- `master-audio-v01.wav` — Mixed stereo master audio stem (-15.5 LUFS) muxed into `video-v01.mp4`.
