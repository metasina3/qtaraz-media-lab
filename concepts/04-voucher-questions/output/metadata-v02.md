# Concept 04 — سه سؤال پیش از ورود فروشگاه به کالابرگ — Production metadata v02

- Run date: 2026-12-28 (UTC)
- Status: Persian-narrated prototype v02 for managerial review. Not published to Instagram.
- Source: `concepts/04-voucher-questions/output/video-v01.mp4` and `subtitles-v01.srt`.
- Original v01 files were not modified, deleted, or overwritten. SHA-256 checks confirmed that all original files remained unchanged.
- Original prompt, brief, script, storyboard, caption, and visual production history: [metadata-v01.md](metadata-v01.md).

## Narration

- Tool: edge-tts 7.4.3, Microsoft Edge online neural text-to-speech.
- Voice: `fa-IR-DilaraNeural` (female, Persian, Iran).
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
| 1 | 0.00–3.00 | 0.03–2.88 | +0% | فروشگاه‌داری و درباره کالابرگ سؤال داری؟ | Inside window |
| 2 | 3.00–9.00 | 3.08–5.48 | +0% | سؤال اول؛ شرایط پذیرندگی چیه؟ | Inside window |
| 3 | 9.00–15.00 | 9.08–11.12 | +0% | سؤال دوم؛ چه تجهیزاتی لازمه؟ | Inside window |
| 4 | 15.00–21.00 | 15.08–18.38 | +0% | سؤال سوم؛ ثبت و پیگیری تراکنش چطور انجام می‌شه؟ | Inside window |
| 5 | 21.00–25.00 | 21.03–24.89 | +30% | قبل از اقدام، ضوابط روز و منابع رسمی رو بررسی کن؛ کدوم سؤال رو بیشتر داری؟ | Inside window |

## Audio and export

- Processing: ffmpeg version 7.1.6-0+deb13u1 Copyright (c) 2000-2026 the FFmpeg developers.
- Voice processing: individual lines balanced, 70 Hz high-pass filter, gentle 2:1 compression, and loudness normalization to −16 LUFS.
- Background: the original v01 ambient/SFX audio, reduced smoothly by 3 dB during speech relative to pauses, then set to −29 LUFS integrated. No music was added.
- The mono narration is placed equally in both stereo channels with −3.01 dB per channel to preserve loudness. A small additional narration gain in the final mix (+0.10 dB) compensates for loudness-gating changes caused by the background audio.
- Video: H.264 stream copied directly from v01 (`-c:v copy`), 1080×1920, 30 fps. The copied video stream hash matches v01.
- Audio: AAC, 192 kb/s target, 48 kHz, stereo.
- MP4: faststart verified (`moov` before `mdat`).
- Standalone voiceover: WAV, mono, 48 kHz, 16-bit PCM.

| Measurement | Integrated loudness | True peak | Mean volume | Max volume |
| --- | --- | --- | --- | --- |
| Original v01 ambience/SFX | -32.19 LUFS | -16.19 dBTP | -34.8 dBFS | -16.2 dBFS |
| Ambience/SFX as used in v02 mix | -29.00 LUFS | -11.43 dBTP | — | — |
| Standalone voiceover-v02.wav | -16.00 LUFS | -2.48 dBTP | -17.9 dBFS | -2.5 dBFS |
| Final video-v02.mp4 | -16.08 LUFS | -4.39 dBTP | -20.5 dBFS | -4.4 dBFS |

| File | Duration | Size (bytes) | SHA-256 |
| --- | --- | ---: | --- |
| [video-v02.mp4](video-v02.mp4) | 25.000 s | 6,720,369 | `41fd8da66bd62235906a8e522e7b375a3d8ef34c0fac6e0b4d3a11ffbd3e53aa` |
| [voiceover-v02.wav](voiceover-v02.wav) | 25.000 s | 2,400,044 | `774177711aa73b2fca7663ecfb5195280ae6bce03091667dec556e0fe0b71014` |

Source video SHA-256: `a35d4a032c26b9946a7d078c13af2c0cbff9b35a7fb6f61d9362b8a858c207c8`.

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
- The closing cue (21–25 s) contains two sentences. To preserve every word and keep the entire line inside the four-second window, it was generated at **+30%** speech rate. This line is noticeably faster than the rest and should be reviewed; a slower delivery would require changing the edit or shortening the copy.
- The displayed numbers in «سؤال ۱», «سؤال ۲» and «سؤال ۳» are spoken as «سؤال اول», «سؤال دوم» and «سؤال سوم».
