# Concept 01 outputs — فروش خوب یعنی سود خوب؟

Prototypes for managerial review. Not published to Instagram.

## Available versions

| Version | Description |
| --- | --- |
| v01 — original | Original cut with ambient sound and sound effects only; no voiceover. |
| v02 — Persian narration | Same visuals with Persian neural voiceover mixed over the original ambient sound and sound effects. |

| File | Description |
| --- | --- |
| [video-v01.mp4](video-v01.mp4) | Original v01 video, ambient/SFX only, no voiceover. |
| [cover-v01.png](cover-v01.png) | Original cover, used for both versions. |
| [subtitles-v01.srt](subtitles-v01.srt) | Persian subtitles, used unchanged for both versions. |
| [metadata-v01.md](metadata-v01.md) | Original prompt, script, storyboard, caption, and v01 production history. |
| [video-v02.mp4](video-v02.mp4) | v02 video with Persian narration, 24 seconds, 1080×1920, 30 fps, H.264/AAC. |
| [voiceover-v02.wav](voiceover-v02.wav) | Standalone v02 Persian voiceover, mono 48 kHz 16-bit PCM. |
| [metadata-v02.md](metadata-v02.md) | v02 narration, voice, cue timing, loudness, and limitations. |

Store MP4 files with Git LFS according to the repository rules. The v02 narration script is `batch2/reels-01-04-v02/editable/produce_v02.py`.

## v01 — original production notes

Prototype v01 for managerial review. Not published to Instagram.

| File | Description | Size (bytes) | SHA-256 |
|---|---|---:|---|
| [`video-v01.mp4`](video-v01.mp4) | Take 5 vertical video (still push-in opening), 1080×1920, 30 fps, 24.0 s, H.264/AAC. Store with Git LFS. | 11,697,667 | `8723a4dbd4b4e180bf09c69c5cf4737c855499662aed26eb86ab2a776885b896` |
| [`cover-v01.png`](cover-v01.png) | Cover image, 1080×1920 PNG. Unchanged approved cover. | 1,336,658 | `5e9d6afeb233f7710a9a8e3f6ed553a4019661164546dc3c7298e8d3f7760293` |
| [`subtitles-v01.srt`](subtitles-v01.srt) | Persian subtitles and end title, UTF-8 SRT. Unchanged approved subtitles. | 520 | `21afb8e47fcd55dd72ece82213ec8d5fb822ab2f9f17bfd2e5365131c2ce8550` |
| [`metadata-v01.md`](metadata-v01.md) | Original prompt, brief, script, storyboard, caption, generation prompts, QA history, technical specifications, and limitations. | 70,330 | `300aff374db676c43bb2ab77cef4880efbbddebdec57e1508ead24f9e8eeff2e` |

### QA history

- **Take 1** failed end-to-end QA: the cash drawer stayed open and the receipts looked like a stiff block (0–2.5 s), the hand on the calculator was severely deformed (around 4–6 s), and the pen-holding hand was deformed while lines appeared unnaturally in the notebook (8–17 s).
- **Take 2** also failed end-to-end QA: the cash drawer was already closed and static (0–2.5 s), a box floated in mid-air next to the owner (2.5–5.5 s), and both hands resting on the counter had severe finger mutations (8–17 s).
- **Take 3** replaces those segments with `1A-v3.mp4` (cash drawer visibly closing, followed by the owner), `1B-shelves-v3.mp4` (camera movement along unbranded shelves), `1C-notebook-v3.mp4` (notebook without hands, 8–12.5 s), and `1C-owner-v3.mp4` (thoughtful owner with hands out of view, 12.5–17 s).

The approved calculator shot from `1B-v2.mp4` (5.5–8 s), the closing plate `1D.mp4` (17–24 s), all Persian subtitle overlays, the cover, and the SRT file are retained. Generation prompts, unused attempts, and remaining limitations are documented in [metadata-v01.md](metadata-v01.md).

The preceding paragraph describes take 3. The current closing plate is reframed.

### QA fix — take 4 (historical)

The review of take 3 (11,432,065 bytes, SHA-256 `a49d8a3eacd3af0ed6ed812e0f92e67b90613b61609da3cc89ea15043126ab5f`) passed the entire middle section (2.50–17.00 s: shelves, calculator, notebook, and owner reflection) and all Persian typography. It found two remaining problems:

- 0.00–2.50 s: in `1A-v3.mp4`, the front of the cash drawer melted or morphed into its casing instead of sliding mechanically. This contradicts the earlier take 3 description of that shot.
- 17.00–24.00 s: in `1D.mp4`, the owner's hands resting on the counter at the bottom of the frame had merged or deformed fingers.

Fixes:

- **Opening (0.00–2.50 s):** new plate `1A-v4.mp4`. The opening now shows a **closed, stationary dark-grey cash drawer and a loose stack of blank paper receipt slips**, rather than an animated closing motion, to avoid AI drawer-morphing artifacts. The camera tilts upward to reveal the owner in his dark navy collared shirt looking down at the receipts. No hands are visible. Source 0.50–3.00 s is used at normal speed.
- **Closing (17.00–24.00 s):** the existing `1D.mp4` was reframed without regenerating it: `crop=918:1632:0:0,scale=1080:1920:flags=lanczos`. This removes the bottom 15% of the frame, including the counter and both hands, and retains the owner's face and chest, the edge of the side monitor, and the upper wall for the end title.
- The middle section (2.50–17.00 s), all Persian subtitle overlays and the end title, the cover, and the SRT file are unchanged.
- The cash-drawer slide and latch sounds were removed from the opening to match the stationary drawer. The audio from 2.50 s onward uses the same source mix.

#### Remaining limitations

- Frames extracted every 0.5 seconds from the new opening plate, the cropped closing plate, and the final video were visually inspected. No visible hands, drawer morphing, logos, readable generated text, or software interfaces were seen in the two corrected sections.
- The closing crop enlarges the image by about 1.18×. Because the monitor is at the far left edge and the owner is on the right, the crop is aligned to the left edge; the owner is positioned toward the right side and part of his shoulder is outside the frame.
- Near the end of the opening shot, the top of the owner's hair is slightly cut off by the upper edge. The opening subtitle partially covers the receipt slips, as before.
- The footage remains AI-generated, with minor continuity differences between shots. Audio was checked through signal measurements rather than direct listening.
- This take 4 file had not undergone a separate automated end-to-end video review at the time of writing. The later review is described below.

### Video specifications — take 4 (historical)

- File: `video-v01.mp4`
- SHA-256: `d6133c25fc694a5447734b93bbe9c6f2e1dd574529666a58b1070d29ed0cc1c0`
- File size: 11,146,644 bytes (11.15 MB).
- Duration: 24.000 s.
- Video: h264 High, 1080×1920, yuv420p, 30/1 fps, 720 frames, bit rate 3,578,177 bit/s.
- Audio: aac, 48000 Hz, 2 channels, bit rate 127,954 bit/s.
- Container: MP4, overall bit rate 3,715,548 bit/s; faststart verified (`moov` before `mdat`).
- Full decode completed without errors. No black segments (minimum 0.1 s) or frozen segments (minimum 1 s) were detected.
- Integrated loudness −30.1 LUFS; true peak −17.6 dBFS.
- Subtle ambient shop sound; no music or voiceover.

`video-v01.mp4` should be stored using Git LFS. Ensure `.gitattributes` tracks this MP4 with `filter=lfs diff=lfs merge=lfs -text`.

### Current QA fix — take 5

The subsequent end-to-end video review of take 4 (11,146,644 bytes, SHA-256 `d6133c25fc694a5447734b93bbe9c6f2e1dd574529666a58b1070d29ed0cc1c0`) passed every second from 2.50 s to 24.00 s. It found one remaining problem, in 0.00–2.50 s: as the camera tilted up in `1A-v4.mp4`, the horizontal lines and slots on the front panel of the cash drawer warped and shimmered.

Fix (opening, 0.00–2.50 s): the opening is now a **crisp still push-in** instead of generated motion. One sharp frame of `1A-v4.mp4`, source frame 13 at 0.50 s (1088×1920), was decoded to PNG. It shows the closed dark-grey cash drawer with straight, clean front-panel slots, the loose blank receipt slips, and the owner's navy shirt at the top; no hands are visible. That still was cropped and graded exactly as in the take 4 assembly (`crop=1080:1920:4:0`, `eq=contrast=1.025:saturation=0.96`). It was then animated as a 75-frame, 30 fps, 1080×1920 documentary push-in: a centred zoom from 1.00 to 1.07 with a smooth ease-in-out curve (smoothstep), resampled with sub-pixel bicubic transforms. Because every frame comes from the same still through a smooth geometric transform, the drawer panel lines cannot warp or shimmer. The unchanged opening subtitle overlay `overlay-1-v2.png` («امروز خوب فروختی؛ چقدر سود کردی؟») was composited on top after the zoom, so the typography stays fixed.

The alternative of cutting to the owner reveal later in `1A-v4.mp4` was not used, because the cash drawer remains visible in every frame of that plate, including the frames where the owner's face is shown.

The new opening was encoded as H.264 and joined to the take 4 file at the existing keyframe at 2.50 s by stream copy. Frames 75–719 (2.50–24.00 s), including the Persian subtitles and the end title, are decoded-pixel-identical to take 4 (matching framemd5). The AAC audio stream was copied from take 4 and is packet-identical, so the ambient audio is unchanged.

Limitation introduced by this fix: the opening no longer tilts up to reveal the owner's face. For the whole 0.00–2.50 s it shows the cash drawer, the loose receipt slips, and the owner's torso behind the counter. The owner's face first appears in later shots.

#### Review of take 5

- All 75 frames of the new opening were decoded and inspected as a contact sheet sampled every 5 frames, plus a grid of drawer close-ups sampled every 3 frames. The front-panel slots and edges stay straight and rigid, with only the smooth enlargement of the push-in. No hands, logos, readable generated text, or software interfaces are visible.
- Frame-to-frame differences rise and fall smoothly with the ease curve, with no jumps. The cut at 2.50 s to the shelf shot is unchanged.
- The fully opaque subtitle pixels are identical across all 75 source frames before encoding.
- This take 5 file has not undergone a separate automated end-to-end video review.

### Current video specifications

- File: `video-v01.mp4`
- SHA-256: `8723a4dbd4b4e180bf09c69c5cf4737c855499662aed26eb86ab2a776885b896`
- File size: 11,697,667 bytes (11.70 MB).
- Duration: 24.000 s.
- Video: h264 High, 1080×1920, yuv420p, 30/1 fps, 720 frames, bit rate 3,761,943 bit/s, bt709.
- Audio: aac LC, 48000 Hz, 2 channels, bit rate 127,954 bit/s.
- Container: MP4, overall bit rate 3,899,222 bit/s; faststart verified (`moov` before `mdat`).
- Full decode completed without errors. No black segments (minimum 0.1 s) or frozen segments (minimum 1 s) were detected.
- Integrated loudness −30.1 LUFS; true peak −17.6 dBFS.
- Subtle ambient shop sound; no music or voiceover.

`video-v01.mp4` should be stored using Git LFS. Ensure `.gitattributes` tracks this MP4 with `filter=lfs diff=lfs merge=lfs -text`.
