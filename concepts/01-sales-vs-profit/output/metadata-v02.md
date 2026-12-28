# Concept 01 — فروش خوب یعنی سود خوب؟ — Production metadata v02

- Run date: 2026-12-28 (UTC)
- Status: Persian-narrated prototype v02 for managerial review. Not published to Instagram.
- Source: `concepts/01-sales-vs-profit/output/video-v01.mp4` and `subtitles-v01.srt`.
- Original v01 files were not modified, deleted, or overwritten. SHA-256 checks confirmed that all original files remained unchanged.
- Original prompt, brief, script, storyboard, caption, and visual production history: [metadata-v01.md](metadata-v01.md).

## Narration

- Tool: edge-tts 7.4.3, Microsoft Edge online neural text-to-speech.
- Voice: `fa-IR-FaridNeural` (male, Persian, Iran).
- Pitch: +0 Hz. Volume setting: +0%.
- Each cue was synthesized separately from the original subtitle text. No words were added or removed and no new product claims were introduced.
- Two-line subtitles are joined with a Persian semicolon (؛) for speech, shortening the pause between lines.
- Only leading and trailing silence was trimmed, retaining short margins with 5 ms fades. No spoken words were cut.
- The script tries the default rate first and increases the rate only when a line does not fit.
- Exact narration inputs: `batch2/reels-01-04-v02/editable/narration-prompts-v02.json`.
- Generation and mixing script: `batch2/reels-01-04-v02/editable/produce_v02.py`.
- Saved TTS clips and detailed production data are in the same editable directory.
- No TTS generation errors occurred during the final render.

## Cue timing

Both versions use [subtitles-v01.srt](subtitles-v01.srt). No separate v02 subtitle file was needed because every narration line fits within its original cue. The cover remains [cover-v01.png](cover-v01.png).

The narration ranges below include the short retained margins around each spoken line.

| Cue | Original subtitle window (s) | Narration placement (s) | Speech rate | Spoken Persian text | Result |
| --- | --- | --- | --- | --- | --- |
| 1 | 0.00–2.50 | 0.08–2.20 | +0% | امروز خوب فروختی؛ چقدر سود کردی؟ | Inside window |
| 2 | 2.50–8.00 | 2.58–5.38 | +0% | فروش بالا همیشه به معنی سود بیشتر نیست. | Inside window |
| 3 | 8.00–17.00 | 8.08–12.21 | +0% | قیمت خرید، هزینه‌ها و موجودی هم باید کنار فروش بررسی بشن. | Inside window |
| 4 | 17.00–21.00 | 17.08–19.88 | +0% | تو فروشگاهت سود واقعی رو چطور حساب می‌کنی؟ | Inside window |
| 5 | 21.00–24.00 | 21.08–22.48 | +0% | سود واقعی رو می‌دونی؟ | Inside window |

## Audio and export

- Processing: ffmpeg version 7.1.6-0+deb13u1 Copyright (c) 2000-2026 the FFmpeg developers.
- Voice processing: individual lines balanced, 70 Hz high-pass filter, gentle 2:1 compression, and loudness normalization to −16 LUFS.
- Background: the original v01 ambient/SFX audio, reduced smoothly by 3 dB during speech relative to pauses, then set to −29 LUFS integrated. No music was added.
- The mono narration is placed equally in both stereo channels with −3.01 dB per channel to preserve loudness. A small additional narration gain in the final mix (+0.75 dB) compensates for loudness-gating changes caused by the background audio.
- Video: H.264 stream copied directly from v01 (`-c:v copy`), 1080×1920, 30 fps. The copied video stream hash matches v01.
- Audio: AAC, 192 kb/s target, 48 kHz, stereo.
- MP4: faststart verified (`moov` before `mdat`).
- Standalone voiceover: WAV, mono, 48 kHz, 16-bit PCM.

| Measurement | Integrated loudness | True peak | Mean volume | Max volume |
| --- | --- | --- | --- | --- |
| Original v01 ambience/SFX | -30.22 LUFS | -17.58 dBTP | -31.8 dBFS | -17.6 dBFS |
| Ambience/SFX as used in v02 mix | -29.00 LUFS | -16.48 dBTP | — | — |
| Standalone voiceover-v02.wav | -16.03 LUFS | -2.09 dBTP | -18.1 dBFS | -2.5 dBFS |
| Final video-v02.mp4 | -16.01 LUFS | -4.05 dBTP | -20.0 dBFS | -4.1 dBFS |

| File | Duration | Size (bytes) | SHA-256 |
| --- | --- | ---: | --- |
| [video-v02.mp4](video-v02.mp4) | 24.000 s | 11,912,220 | `b233c7d3d0fda757ccbf7a1a22a5b32005a08d476254d1416857d9e2cf1704ff` |
| [voiceover-v02.wav](voiceover-v02.wav) | 24.000 s | 2,304,044 | `4a14c2b22e57bad14dd0403cf4b30807f0ffc2f71d54ad4bc57f963d252cc838` |

Source video SHA-256: `8723a4dbd4b4e180bf09c69c5cf4737c855499662aed26eb86ab2a776885b896`.

## Verification

- Full decoding of the final MP4 and WAV completed without errors.
- Video, mixed audio, and standalone voiceover durations match v01 exactly.
- Every cue contains non-silent narration, stays within its subtitle window, and does not overlap another cue.
- Each delivered narration segment was compared with its saved TTS source, including the ending, and with the final mix.
- Voiceover clipped samples: 0.
- Sampled frames from the v02 video were visually inspected; the video stream itself is identical to the previously reviewed v01.
- Detailed measurements: `batch2/reels-01-04-v02/editable/qa-v02.json`.

## Limitations

- Narration is a generic Microsoft neural synthetic voice; it does not imitate a specific person.
- The original footage was not lip-synced to the new narration. The narration is an off-screen voiceover.
- All visual limitations documented in [metadata-v01.md](metadata-v01.md) remain because the video stream is unchanged.
- Audio was verified through signal analysis and spectrogram inspection, not by direct human listening. Automated Whisper transcription was also attempted on the final audio, but it made many errors on these colloquial Persian lines, including on the unprocessed TTS clips, so it was not treated as a reliable pronunciation check. A Persian-speaking reviewer should listen before approval.
- Some longer subtitle windows contain no narration after the spoken line ends. The original subtitle timing and burned-in text were retained.
