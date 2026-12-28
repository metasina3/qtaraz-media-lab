# Concept 01 — فروش خوب یعنی سود خوب؟ — Production metadata v01

- Run date: 2026-12-28
- Status: prototype for managerial review. Not published to Instagram.
- Revision: take 5, still push-in opening replacing the take 4 opening after video QA, 2026-12-28. Previous revision: take 4, corrected opening and reframed closing after take 3 video QA.
- Concept: creative concept only; fictional shop owner and shop. No product claims, testimonials, or software interfaces.

## QA revision — take 2 (historical)

The initial render of `output/video-v01.mp4` (11,280,649 bytes) failed end-to-end video QA because of three motion and hand artifacts:

- 0.00–2.50 s: the cash drawer remained open and static, and the receipts looked like a stiff block.
- 2.50–8.00 s: at approximately 4–6 s, the hand pressing calculator keys had severe anatomical mutations.
- 8.00–17.00 s: the hand holding the pen was severely mutated, and lines appeared on the paper without a natural action.

That review passed the Persian typography, safe margins, cover thumbnail, and closing portrait (17–24 s). The first three segments were regenerated at 1080p. The closing plate `1D.mp4`, cover image, and SRT file are unchanged.

### Regenerated plates

- `1A-v2.mp4`: the owner pushes the dark-grey cash drawer closed within the first second, then looks down at separate thin, blank paper slips on the counter.
- `1B-v2.mp4`: a combined 5.5-second plate made from `1B-restock-v2-retry2.mp4` (source 0.60–3.60 s) and `1B-calc-v2.mp4` (source 0.30–2.80 s). The calculator shot contains no hands.
- `1C-v2.mp4`: medium three-quarter shot of the owner looking at an open notebook, with his hands resting beside the notebook and a pen lying on the counter. No writing.

### Revision retries

- All revision generation calls returned an asset; none reported a technical failure.
- `kf-1B-calc-v2.jpg` was rejected because the calculator keys showed numbers. `kf-1B-calc-v2-retry1.jpg` has blank keys and was used.
- `1B-restock-v2.mp4` was rejected because the owner pushed the box out of the right side of the frame.
- `1B-restock-v2-retry1.mp4` was rejected because the box dropped below the shelf onto a lower surface.
- `kf-1B-restock-v2-retry2.jpg` was not animated because the shelf action sat too low in the frame. The selected restocking video, `1B-restock-v2-retry2.mp4`, was newly generated from the earlier keyframe `kf-1B-retry1.jpg`.

### Subtitle placement

The Persian wording, timing, font, and styling are unchanged. The opening subtitle was moved down from a center y of 800 to 1130 so that it would not cover the owner's face as he looks down. It remains within the safe margins. The other four overlays are unchanged.

### Revision review and remaining limitations

- Frames were extracted every 0.5 seconds across every regenerated plate and the revised final video, and all contact sheets were visually inspected. Additional detailed frames and cut boundaries were checked.
- The revised footage shows no severe hand mutations, logos, readable text, or software interfaces in the inspected frames.
- The footage remains AI-generated, with minor continuity differences in the shop background and the owner's appearance between shots.
- In the restocking shot, the box is held above the shelf for part of the movement before it is set down.
- The calculator shot has a large area of empty countertop. The notebook pages appear nearly blank, and the nine-second notebook shot is deliberately restrained, with little movement.
- Audio was checked through signal measurements rather than direct listening.
- This revised file has not undergone a separate automated end-to-end video review.

## QA revision — take 3 (historical)

Take 2 (11,428,791 bytes, SHA-256 `7982e5503fafb51e67c84435e0765141b8e8bb3abb3ae21601d4d7d614a63461`) failed the subsequent end-to-end video review. The take 2 notes above had described the opening drawer as closing and the inspected frames as free of severe hand mutations; that later review contradicted those observations.

- 0.00–2.50 s: the cash drawer was already closed and remained static.
- 2.50–5.50 s: a box floated in mid-air next to the owner.
- 8.00–17.00 s: both hands resting on the counter had severe finger mutations.

The same review approved the calculator and loose blank receipt slips shot (5.50–8.00 s, from `1B-v2.mp4`), the closing portrait `1D.mp4` (17.00–24.00 s), all Persian subtitles and typography, their timing, `cover-v01.png`, and `subtitles-v01.srt`. All of these are retained. The calculator and closing segments were compared frame by frame with take 2; only negligible re-encoding differences were found.

### New plates

Four replacement videos were generated as 9:16 image-to-video clips, each requested at 1080p and 5 seconds.

| Plate | Resolution | Frame rate | Duration | SHA-256 |
|---|---|---|---|---|
| `1A-v3.mp4` | 1088×1920 | 24/1 | 5.042 s | `40418585c159cf129e0e1299636934630fb183d7063e62cd0f26ee01427d641f` |
| `1B-shelves-v3.mp4` | 1088×1920 | 24/1 | 5.042 s | `5c0d845b0dda4ad400c9dde40dc6e1f7e67039fee4c63572495d246c4f85bbbd` |
| `1C-notebook-v3.mp4` | 1088×1920 | 24/1 | 5.042 s | `febfdbf562c14862d7c96c94cf0473b18da129c9bae77cb20a1b2233de430084` |
| `1C-owner-v3.mp4` | 1088×1920 | 24/1 | 5.042 s | `a0c31f98757152edc82ba14c71ee74bc511f5b5ee404272daaf1dba88e5df172` |

- `1A-v3.mp4`: starts with the dark-grey cash drawer clearly open beside blank receipt slips. The drawer slides shut, and the camera tilts up to the owner in his dark navy collared shirt looking down at the slips. Source 0.00–3.25 s is played at 1.3× speed to fit 2.50 s and include the reveal of his face.
- `1B-shelves-v3.mp4`: camera movement along unbranded grocery shelves with glass jars of grains and beans, plain boxes, and navy shelving. No people or hands. This replaces the restocking action in the original storyboard.
- `1C-notebook-v3.mp4`: angled tabletop push-in on an open notebook with faint unreadable pencil marks, a dark pen, and blank receipt slips. No hands.
- `1C-owner-v3.mp4`: the owner, based on `ref-owner.jpg`, looks thoughtfully down toward the counter. His hands remain out of view.

### Take 3 generation attempts

- All 11 generation calls in this revision (7 images and 4 videos) returned an asset. No generation call reported a technical failure, and the first video generated for each replacement shot was used.
- `kf-1A-v3.jpg` showed an open drawer but was not animated; `kf-1A-v3-retry1.jpg` was selected because it showed a clearer, larger cash drawer.
- `kf-1C-owner-v3.jpg` placed the owner's mouth and chin where the fixed subtitle would cover them. A cropped version, `kf-1C-owner-v3-crop.jpg`, was too tight at the top of his head.
- `kf-1C-owner-v3-retry1.jpg` showed the owner looking ahead rather than downward.
- `kf-1C-owner-v3-retry2.jpg` showed him looking downward with his face above the subtitle and was used.

### Take 3 review and remaining limitations

- Frames were extracted every 0.5 seconds across all four new plates and the final video. Every contact sheet was visually inspected, as were frames immediately before and after each cut.
- In the inspected frames, the cash drawer visibly moves from open to closed. The new plates contain no floating objects, no visible hands, no logos, no readable generated text, and no software interfaces.
- The opening drawer closes without a visible hand pushing it, in order to avoid hand artifacts.
- The fixed opening subtitle partially covers the front of the cash drawer; the opening and closing movement remains visible around it. The subtitle from 8 to 17 seconds covers the lower part of the notebook and the owner's upper chest, but not his face.
- The footage remains AI-generated. The owner's facial appearance and the shop background vary slightly between shots. The notebook in the 8.00–12.50 s shot is a plain bound notebook, while the notebook in the 12.50–17.00 s shot is spiral-bound.
- The shelf, notebook, and calculator shots contain areas of empty wall or countertop. The shelf shot replaces the original restocking shot.
- Audio was checked through signal measurements rather than direct listening.
- This take 3 file has not undergone a separate automated end-to-end video review.

## QA revision — take 4 (historical)

The review of take 3 (11,432,065 bytes, SHA-256 `a49d8a3eacd3af0ed6ed812e0f92e67b90613b61609da3cc89ea15043126ab5f`) passed the entire middle section (2.50–17.00 s: shelves, calculator, notebook, and owner reflection) and all Persian typography. It found two remaining problems:

- 0.00–2.50 s: in `1A-v3.mp4`, the front of the cash drawer melted or morphed into its casing instead of sliding mechanically. This contradicts the earlier take 3 description of that shot.
- 17.00–24.00 s: in `1D.mp4`, the owner's hands resting on the counter at the bottom of the frame had merged or deformed fingers.

Fixes:

- **Opening (0.00–2.50 s):** new plate `1A-v4.mp4`. The opening now shows a **closed, stationary dark-grey cash drawer and a loose stack of blank paper receipt slips**, rather than an animated closing motion, to avoid AI drawer-morphing artifacts. The camera tilts upward to reveal the owner in his dark navy collared shirt looking down at the receipts. No hands are visible. Source 0.50–3.00 s is used at normal speed.
- **Closing (17.00–24.00 s):** the existing `1D.mp4` was reframed without regenerating it: `crop=918:1632:0:0,scale=1080:1920:flags=lanczos`. This removes the bottom 15% of the frame, including the counter and both hands, and retains the owner's face and chest, the edge of the side monitor, and the upper wall for the end title.
- The middle section (2.50–17.00 s), all Persian subtitle overlays and the end title, the cover, and the SRT file are unchanged.
- The cash-drawer slide and latch sounds were removed from the opening to match the stationary drawer. The audio from 2.50 s onward uses the same source mix.

One replacement video was generated: `1A-v4.mp4`, 9:16 image-to-video requested at 1080p and 5 seconds; delivered as 1088×1920, 24 fps, 5.042 s, SHA-256 `59ab4c69fc51b682b90a00e3a077e935182ddc6d6e9f9f317ee9cd68edb410cd`. Two starting images were generated from `ref-owner.jpg`. The first, `kf-1A-v4-alt.jpg`, was not animated because the cash drawer was cut off at the left edge. The second, `kf-1A-v4.jpg`, was used. All three generation calls returned an asset; none failed.

Comparison of the retained middle section (2.50–17.00 s) with take 3 found only negligible re-encoding differences (mean absolute difference 0.51 on a 0–255 grayscale scale, measured on downscaled frames).

### Take 4 review and remaining limitations

- Frames extracted every 0.5 seconds from the new opening plate, the cropped closing plate, and the final video were visually inspected. No visible hands, drawer morphing, logos, readable generated text, or software interfaces were seen in the two corrected sections.
- The closing crop enlarges the image by about 1.18×. Because the monitor is at the far left edge and the owner is on the right, the crop is aligned to the left edge; the owner is positioned toward the right side and part of his shoulder is outside the frame.
- Near the end of the opening shot, the top of the owner's hair is slightly cut off by the upper edge. The opening subtitle partially covers the receipt slips, as before.
- The footage remains AI-generated, with minor continuity differences between shots. Audio was checked through signal measurements rather than direct listening.
- This take 4 file had not undergone a separate automated end-to-end video review at the time of writing. The later review is described in the take 5 section.

## QA revision — take 5 (current)

The subsequent end-to-end video review of take 4 (11,146,644 bytes, SHA-256 `d6133c25fc694a5447734b93bbe9c6f2e1dd574529666a58b1070d29ed0cc1c0`) passed every second from 2.50 s to 24.00 s. It found one remaining problem, in 0.00–2.50 s: as the camera tilted up in `1A-v4.mp4`, the horizontal lines and slots on the front panel of the cash drawer warped and shimmered.

Fix (opening, 0.00–2.50 s): the opening is now a **crisp still push-in** instead of generated motion. One sharp frame of `1A-v4.mp4`, source frame 13 at 0.50 s (1088×1920), was decoded to PNG. It shows the closed dark-grey cash drawer with straight, clean front-panel slots, the loose blank receipt slips, and the owner's navy shirt at the top; no hands are visible. That still was cropped and graded exactly as in the take 4 assembly (`crop=1080:1920:4:0`, `eq=contrast=1.025:saturation=0.96`). It was then animated as a 75-frame, 30 fps, 1080×1920 documentary push-in: a centred zoom from 1.00 to 1.07 with a smooth ease-in-out curve (smoothstep), resampled with sub-pixel bicubic transforms. Because every frame comes from the same still through a smooth geometric transform, the drawer panel lines cannot warp or shimmer. The unchanged opening subtitle overlay `overlay-1-v2.png` («امروز خوب فروختی؛ چقدر سود کردی؟») was composited on top after the zoom, so the typography stays fixed.

The alternative of cutting to the owner reveal later in `1A-v4.mp4` was not used, because the cash drawer remains visible in every frame of that plate, including the frames where the owner's face is shown.

The new opening was encoded as H.264 and joined to the take 4 file at the existing keyframe at 2.50 s by stream copy. Frames 75–719 (2.50–24.00 s), including the Persian subtitles and the end title, are decoded-pixel-identical to take 4 (matching framemd5). The AAC audio stream was copied from take 4 and is packet-identical, so the ambient audio is unchanged.

Limitation introduced by this fix: the opening no longer tilts up to reveal the owner's face. For the whole 0.00–2.50 s it shows the cash drawer, the loose receipt slips, and the owner's torso behind the counter. The owner's face first appears in later shots.

Build files are in `../plates/fix-v5/`: `push.py` (still extraction and push-in), `still-0.5-graded.png` (graded still, SHA-256 `f0ae93860374121df9a1bcfc0b90f73c3ac3e782f6457abe5b057f2d07ab469a`), and `video-v01-take4-backup.mp4` (previous file). No new AI generation was used for this revision.

### Take 5 review and remaining limitations

- All 75 frames of the new opening were decoded and inspected as a contact sheet sampled every 5 frames, plus a grid of drawer close-ups sampled every 3 frames. The front-panel slots and edges stay straight and rigid, with only the smooth enlargement of the push-in. No hands, logos, readable generated text, or software interfaces are visible.
- Frame-to-frame differences rise and fall smoothly with the ease curve, with no jumps. The cut at 2.50 s to the shelf shot is unchanged.
- The fully opaque subtitle pixels are identical across all 75 source frames before encoding.
- The opening is a still image with a digital push-in, so it has no natural subject motion, such as breathing or blinking.
- The footage remains AI-generated, with minor continuity differences between shots. Audio was checked through signal measurements rather than direct listening.
- This take 5 file has not undergone a separate automated end-to-end video review.

## Original prompt

Source: `../prompt.md`

```text
Create short coherent cinematic plates for a vertical 9:16, 24-second Iranian neighborhood grocery retail educational reel. Start immediately on a close-up of anonymous paper receipts and a cash drawer, then reveal a thoughtful adult shop owner in a believable modern small shop; natural fluorescent/daylight mix, subtle navy and cool blue accents, grounded documentary realism. Quick cuts of shelves, calculator, restocking and a notebook with no readable sensitive numbers. End with a restrained portrait and uncluttered negative space for post-production title. 24/30 fps, realistic hands, consistent subject and shop across shots. No logos, no screen text, no financial claims, no fake product UI, no visible personal data, no music; use minimal original ambient shop sound. Do NOT generate Persian lettering in the footage. Add exact text from brief in post. Keep the final scene open for 3 seconds. Show ordinary retail operations, not a sales testimonial.
```

## Original brief and storyboard

Source: `../brief.md`

## فروش خوب یعنی سود خوب؟

- Objective: make a shop owner curious about knowing profit rather than only revenue.
- Audience: retailers and managers.
- Format: cinematic story, 24 seconds, 9:16.
- Hook (0–2s): A shop owner closes a drawer and looks at a stack of anonymous receipts. Subtitle: «امروز خوب فروختی؛ چقدر سود کردی؟»
- 2–8s: Fast close-ups of restocking, receipt and calculator. Narration: «فروش بالا همیشه به معنی سود بیشتر نیست.»
- 8–17s: Owner compares simple anonymized purchase, sales and expense figures in a paper notebook. Narration: «قیمت خرید، هزینه‌ها و موجودی هم باید کنار فروش بررسی بشن.»
- 17–24s: Calm owner in shop, screen unobtrusive or facing away. Narration: «تو فروشگاهت سود واقعی رو چطور حساب می‌کنی؟» End text: «سود واقعی رو می‌دونی؟»
- CTA: invite genuine conversation in comments; no product claim.
- Status: creative concept, not a demonstration.

## Final script

All lines are burned-in Persian text. The lines described as narration in the original brief were not voiced. The end title is also included in the SRT.

```srt
1
00:00:00,000 --> 00:00:02,500
امروز خوب فروختی؛ چقدر سود کردی؟

2
00:00:02,500 --> 00:00:08,000
فروش بالا همیشه به معنی سود بیشتر نیست.

3
00:00:08,000 --> 00:00:17,000
قیمت خرید، هزینه‌ها و موجودی هم باید کنار فروش بررسی بشن.

4
00:00:17,000 --> 00:00:21,000
تو فروشگاهت سود واقعی رو چطور حساب می‌کنی؟

5
00:00:21,000 --> 00:00:24,000
سود واقعی رو می‌دونی؟
```

## Final storyboard and edit

The hook was extended from the original 2 seconds to 2.5 seconds, following the production timeline; the montage therefore runs from 2.5 to 8 seconds.

| Timeline | Source plate | Source in | Speed | Description |
|---|---|---:|---:|---|
| 0.00–2.50 s | 1A-v4 | 0.50 s | 1.00× | Closed, stationary dark-grey cash drawer and a loose stack of blank paper receipt slips; camera tilts up to the owner looking down at the slips. |
| 2.50–5.50 s | 1B-shelves-v3 | 0.00 s | 1.00× | Camera movement along unbranded grocery shelves; no people or hands. |
| 5.50–8.00 s | 1B-v2 | 3.00 s | 1.00× | Retained approved shot of a plain calculator and loose blank paper slips; no hands. |
| 8.00–12.50 s | 1C-notebook-v3 | 0.00 s | 1.00× | Slow push-in on an open notebook, dark pen, and blank receipt slips; no hands. |
| 12.50–17.00 s | 1C-owner-v3 | 0.00 s | 1.00× | Owner looks thoughtfully down toward the notebook on the counter; hands out of view. |
| 17.00–24.00 s | 1D | 0.00 s | 1.00× | Reframed chest-up portrait with the bottom 15% removed to exclude the counter and hands; question until 21 s, then end title «سود واقعی رو می‌دونی؟» from 21 to 24 s. |

All segments before 17.00 s are cropped centrally from 1088×1920 to 1080×1920 with no additional zoom. The closing segment uses the crop described in the take 4 notes. Cuts are hard cuts. Current assembly script: `../plates/assemble-v4.py`. Current audio is prepared by `../plates/prepare-v4.py` and `../plates/audio-v4.py`.

## Original caption

Source: `../caption.md`

فروش بالا همیشه یعنی سود بالا؟ 🤔
قیمت خرید، هزینه‌ها و موجودی هم در کنار فروش اهمیت دارن.
شما سود واقعی فروشگاهتون رو چطور حساب می‌کنید؟

## Tools and models

- `bot/media` `generateImage`: reference portrait and 9:16 keyframes, using the reference portrait for continuity.
- `bot/media` `generateVideo`: 9:16 image-to-video requested at 1080p.
- The generation tools did not return model names or versions; none are claimed here.
- ffmpeg version 7.1.6-0+deb13u1 Copyright (c) 2000-2026 the FFmpeg developers; libx264 and AAC encoding.
- Python, NumPy, and Pillow 13.0.0 with libraqm. Persian text rendered with Vazirmatn Bold and ExtraBold, RTL, language `fa`.
- Text styling: white `#FFFFFF`, navy `#0F1E3A` at approximately 82% opacity, electric-blue `#2563EB` accents. All overlays are within x 110–970 and y 260–1520.
- Encoding: CRF 20, maxrate 3800k, bufsize 7600k, yuv420p, faststart; AAC 128k.
- Cover: clean frame from plate 1D at 6.2 s with the title added in post.

## Audio

Original ambient sound effects only, synthesized with Python/NumPy: soft room tone and ventilation and subtle movement sounds. The opening cash-drawer slide, latch, and paper sounds from take 3 were removed because the opening now shows a closed, stationary cash drawer. The restocking shelf sounds from take 2 were removed because the shelf shot now contains only camera movement. The calculator taps and pen-writing sounds remain removed. The closing section retains the original ambient audio. No music and no voiceover. All audio generated with the video plates was discarded.

Measured integrated loudness: −30.1 LUFS; true peak: −17.6 dBFS. The mix is intentionally quiet background ambience.

## Retries and limitations — initial render (historical)

- All recorded generation calls returned an asset; no generation call reported a technical failure.
- Calculator keyframe: the initial still showed a flat device without recognizable calculator keys, and the first retry showed markings on the calculator keys. A second retry removed those markings, and the resulting still was used for a separate 4-second calculator video. Only that calculator video was generated.
- Restocking video: the first 1B plate produced an unnatural extra hand during the movement. It was rejected. A new keyframe and one replacement video (`1B-retry1`) were generated and used instead.
- Plates 1A, 1C, and 1D were used from their first generations.
- The footage is AI-generated. The owner and shop are broadly consistent, but shelf arrangement, background details, and facial appearance vary slightly between shots. The opening receipts have somewhat sculptural folds. Some generated hand poses remain slightly stiff.
- The receipt detail cut returns to the beginning of the calculator plate in a tighter crop, avoiding later frames in which the receipt paper moved unnaturally.
- The notebook section is a single continuous nine-second shot.
- Generated plates were 1088×1920 at 24 fps. They were cropped to 1080×1920 and converted to 30 fps by frame repetition, without optical-flow interpolation.
- Visual review used extracted frames across every plate and the final render, including the cover. The full final file was decoded without errors; no black segments or frozen segments were detected by FFmpeg. Audio was checked through signal measurements rather than direct listening.

## ffprobe

- File: `video-v01.mp4`
- SHA-256: `8723a4dbd4b4e180bf09c69c5cf4737c855499662aed26eb86ab2a776885b896`
- File size: 11,697,667 bytes (11.70 MB).
- Duration: 24.000 s.
- Video: h264 High, 1080×1920, yuv420p, 30/1 fps, 720 frames, bit rate 3,761,943 bit/s.
- Audio: aac, 48000 Hz, 2 channels, bit rate 127,954 bit/s.
- Container: MP4, overall bit rate 3,899,222 bit/s; faststart verified (`moov` before `mdat`).
- Full decode completed without errors. No black segments (minimum 0.1 s) or frozen segments (minimum 1 s) were detected.

```json
{
    "streams": [
        {
            "index": 0,
            "codec_name": "h264",
            "codec_long_name": "H.264 / AVC / MPEG-4 AVC / MPEG-4 part 10",
            "profile": "High",
            "codec_type": "video",
            "codec_tag_string": "avc1",
            "codec_tag": "0x31637661",
            "width": 1080,
            "height": 1920,
            "coded_width": 1080,
            "coded_height": 1920,
            "closed_captions": 0,
            "film_grain": 0,
            "has_b_frames": 2,
            "pix_fmt": "yuv420p",
            "level": 41,
            "color_range": "tv",
            "color_space": "bt709",
            "color_transfer": "bt709",
            "color_primaries": "bt709",
            "chroma_location": "left",
            "field_order": "progressive",
            "refs": 1,
            "is_avc": "true",
            "nal_length_size": "4",
            "id": "0x1",
            "r_frame_rate": "30/1",
            "avg_frame_rate": "30/1",
            "time_base": "1/15360",
            "start_pts": 0,
            "start_time": "0.000000",
            "duration_ts": 368640,
            "duration": "24.000000",
            "bit_rate": "3761943",
            "bits_per_raw_sample": "8",
            "nb_frames": "720",
            "extradata_size": 50,
            "disposition": {
                "default": 1,
                "dub": 0,
                "original": 0,
                "comment": 0,
                "lyrics": 0,
                "karaoke": 0,
                "forced": 0,
                "hearing_impaired": 0,
                "visual_impaired": 0,
                "clean_effects": 0,
                "attached_pic": 0,
                "timed_thumbnails": 0,
                "non_diegetic": 0,
                "captions": 0,
                "descriptions": 0,
                "metadata": 0,
                "dependent": 0,
                "still_image": 0,
                "multilayer": 0
            },
            "tags": {
                "language": "und",
                "handler_name": "VideoHandler",
                "vendor_id": "[0][0][0][0]",
                "encoder": "Lavc61.19.101 libx264"
            }
        },
        {
            "index": 1,
            "codec_name": "aac",
            "codec_long_name": "AAC (Advanced Audio Coding)",
            "profile": "LC",
            "codec_type": "audio",
            "codec_tag_string": "mp4a",
            "codec_tag": "0x6134706d",
            "sample_fmt": "fltp",
            "sample_rate": "48000",
            "channels": 2,
            "channel_layout": "stereo",
            "bits_per_sample": 0,
            "initial_padding": 0,
            "id": "0x2",
            "r_frame_rate": "0/0",
            "avg_frame_rate": "0/0",
            "time_base": "1/48000",
            "start_pts": 0,
            "start_time": "0.000000",
            "duration_ts": 1152000,
            "duration": "24.000000",
            "bit_rate": "127954",
            "nb_frames": "1126",
            "extradata_size": 5,
            "disposition": {
                "default": 1,
                "dub": 0,
                "original": 0,
                "comment": 0,
                "lyrics": 0,
                "karaoke": 0,
                "forced": 0,
                "hearing_impaired": 0,
                "visual_impaired": 0,
                "clean_effects": 0,
                "attached_pic": 0,
                "timed_thumbnails": 0,
                "non_diegetic": 0,
                "captions": 0,
                "descriptions": 0,
                "metadata": 0,
                "dependent": 0,
                "still_image": 0,
                "multilayer": 0
            },
            "tags": {
                "language": "und",
                "handler_name": "SoundHandler",
                "vendor_id": "[0][0][0][0]"
            }
        }
    ],
    "format": {
        "filename": "video-v01.mp4",
        "nb_streams": 2,
        "nb_programs": 0,
        "nb_stream_groups": 0,
        "format_name": "mov,mp4,m4a,3gp,3g2,mj2",
        "format_long_name": "QuickTime / MOV",
        "start_time": "0.000000",
        "duration": "24.000000",
        "size": "11697667",
        "bit_rate": "3899222",
        "probe_score": 100,
        "tags": {
            "major_brand": "isom",
            "minor_version": "512",
            "compatible_brands": "isomiso2avc1mp41",
            "encoder": "Lavf61.7.103"
        }
    }
}
```

## Generation prompts

Exact prompts used for each generation, including rejected attempts.

### Image: ref-owner

```text
Photorealistic vertical cinematic documentary still of a fictional adult Iranian male neighborhood grocery shop owner, about 40 years old, short dark slightly wavy hair, neatly trimmed short dark beard, olive skin, wearing a plain dark navy collared button-up shirt with sleeves rolled to the forearms. He stands behind a light stone checkout counter in his modern small Tehran neighborhood grocery shop. Behind him are pale wood shelves with navy blue metal uprights, filled with plain solid-color unbranded boxes, glass jars of rice and dried legumes, and a crate of fresh oranges; a large window on the left lets in soft daylight mixed with neutral overhead fluorescent lighting. Natural restrained thoughtful expression, mouth closed. Medium shot, waist up, his face in the middle-upper area, generous space above him. Shallow depth of field, 35mm cinema lens, realistic skin texture, subtle cool blue and natural color grade. No other people. Absolutely no text, letters, numbers, labels, signs, logos, brands, barcodes, screens, bank cards or money anywhere. All packaging is completely blank.
```

### Image: kf-1B

```text
Close-up at shelf height in the grocery shop: the shop owner's hands and navy rolled sleeves place a plain cream-colored unlabeled cardboard grocery box onto a pale wooden shelf with navy blue uprights. Nearby are glass jars of rice and chickpeas and other plain solid-color unbranded boxes. The owner's face is partially visible and softly blurred in the background. Dynamic documentary composition. Use the reference image for the exact same man, facial features, hair, beard, navy collared shirt with rolled sleeves, and the same grocery shop with pale wood shelves, navy uprights, glass jars and plain boxes. Photorealistic vertical 9:16 cinematic documentary frame, natural daylight and fluorescent mix, subtle cool blue grade. Only this one person. No text, letters, numbers, symbols, labels, logos, brands, barcodes, screens, money or bank cards anywhere. Realistic anatomically correct hands.
```

### Image: kf-1A

```text
Low close-up starting frame at the light stone checkout counter. In the sharp foreground, a plain dark navy metal cash drawer is slightly open beneath the counter, its interior empty and dark. A prominent stack of several curled, completely blank white thermal paper receipts lies on the counter beside it. The shop owner's right hand is pushing the cash drawer closed. In the upper background, the same shop owner is visible but softly out of focus, looking down thoughtfully at the receipts. Strong immediate foreground detail. Use the reference image for the exact same man, facial features, hair, beard, navy collared shirt with rolled sleeves, and the same grocery shop with pale wood shelves, navy uprights, glass jars and plain boxes. Photorealistic vertical 9:16 cinematic documentary frame, natural daylight and fluorescent mix, subtle cool blue grade. Only this one person. No text, letters, numbers, symbols, labels, logos, brands, barcodes, screens, money or bank cards anywhere. Realistic anatomically correct hands.
```

### Image: kf-1C

```text
Medium-close three-quarter shot of the shop owner behind the light stone counter, leaning slightly forward and looking down at an open plain navy-covered paper notebook. He holds a simple dark pen in his right hand above the notebook, left hand resting naturally on the page. The notebook pages show only three simple columns divided by thin lines, containing a few short abstract horizontal dashes, no writing or numbers. His face and hands are both clearly visible in the central portion of the frame. Same grocery shelves behind him. Use the reference image for the exact same man, facial features, hair, beard, navy collared shirt with rolled sleeves, and the same grocery shop with pale wood shelves, navy uprights, glass jars and plain boxes. Photorealistic vertical 9:16 cinematic documentary frame, natural daylight and fluorescent mix, subtle cool blue grade. Only this one person. No text, letters, numbers, symbols, labels, logos, brands, barcodes, screens, money or bank cards anywhere. Realistic anatomically correct hands.
```

### Image: kf-1D

```text
Calm restrained waist-up portrait of the shop owner standing on the right third of the frame behind the light stone counter, looking quietly toward the window on the left, mouth closed, natural relaxed expression. His face is around the middle height of the image. The upper-left and upper-center area is a generous uncluttered expanse of softly blurred plain warm gray wall, suitable for adding a title later. A small unobtrusive black monitor at the far lower-left edge shows only its plain back, no screen visible. Softly blurred grocery shelves. Use the reference image for the exact same man, facial features, hair, beard, navy collared shirt with rolled sleeves, and the same grocery shop with pale wood shelves, navy uprights, glass jars and plain boxes. Photorealistic vertical 9:16 cinematic documentary frame, natural daylight and fluorescent mix, subtle cool blue grade. Only this one person. No text, letters, numbers, symbols, labels, logos, brands, barcodes, screens, money or bank cards anywhere. Realistic anatomically correct hands.
```

### Image: kf-1B-calc

```text
Overhead close-up on the light stone checkout counter: the shop owner's right hand with navy sleeve presses a plain dark gray desk calculator. The calculator has completely blank unmarked keys and its display is turned away or hidden from camera, no digits visible. Beside it lies a roll of completely blank white receipt paper with a curled strip unrolled across the counter. Shallow depth of field. Use the reference image for the exact same man, facial features, hair, beard, navy collared shirt with rolled sleeves, and the same grocery shop with pale wood shelves, navy uprights, glass jars and plain boxes. Photorealistic vertical 9:16 cinematic documentary frame, natural daylight and fluorescent mix, subtle cool blue grade. Only this one person. No text, letters, numbers, symbols, labels, logos, brands, barcodes, screens, money or bank cards anywhere. Realistic anatomically correct hands.
```

### Video: 1D

Requested duration: 8 s; resolution: 1080p; starting image: `kf-1D.jpg`.

```text
Calm restrained portrait. The shop owner stands quietly behind the counter, breathing naturally, blinking once, with a very subtle shift of his gaze. His hands remain resting on the counter. Locked-off stable camera, preserving the large empty wall space in the upper part of the frame. The monitor remains facing away. Continuous single shot, photorealistic grounded documentary cinematography. Preserve the exact identity, clothing and shop from the first frame. Natural realistic hands. The man remains silent with his mouth closed. No other people. Do not introduce any text, letters, numbers, logos, labels, brands, screens, money or cards. All paper and packaging remain blank.
```

### Image: kf-1B-calc-retry1

```text
Overhead close-up on the light stone checkout counter. A traditional physical desktop calculator with a grid of raised, separate, completely blank plain gray and white rubber buttons is clearly recognizable as a calculator. Its display area is obscured by the angle or covered, showing no digits. The shop owner's right hand, with navy rolled sleeve, presses one raised button with his index finger; only his forearm and hand are in frame. Beside the calculator is a roll of completely blank white receipt paper with a curled strip. No smartphones, no flat touchscreens. Use the reference image for the exact same man, facial features, hair, beard, navy collared shirt with rolled sleeves, and the same grocery shop with pale wood shelves, navy uprights, glass jars and plain boxes. Photorealistic vertical 9:16 cinematic documentary frame, natural daylight and fluorescent mix, subtle cool blue grade. Only this one person. No text, letters, numbers, symbols, labels, logos, brands, barcodes, screens, money or bank cards anywhere. Realistic anatomically correct hands.
```

### Video: 1A

Requested duration: 5 s; resolution: 1080p; starting image: `kf-1A.jpg`.

```text
Immediately, within the first half second, the open dark cash drawer in the foreground slides shut quickly and latches closed. The man's hand lightly touches the stack of blank white receipts. Then the camera tilts upward and racks focus to reveal the thoughtful shop owner's face clearly by the first second. He lifts his gaze slightly and pauses, pensive. Complete the drawer close and the reveal within the first 1.5 seconds. Continuous single shot, photorealistic grounded documentary cinematography. Preserve the exact identity, clothing and shop from the first frame. Natural realistic hands. The man remains silent with his mouth closed. No other people. Do not introduce any text, letters, numbers, logos, labels, brands, screens, money or cards. All paper and packaging remain blank.
```

### Video: 1B

Requested duration: 6 s; resolution: 1080p; starting image: `kf-1B.jpg`.

```text
The shop owner briskly and naturally slides the plain cream cardboard box onto the wooden grocery shelf, releases it, and adjusts it beside the glass jar. Subtle lateral handheld camera movement, energetic but realistic documentary restocking action. Continuous single shot, photorealistic grounded documentary cinematography. Preserve the exact identity, clothing and shop from the first frame. Natural realistic hands. The man remains silent with his mouth closed. No other people. Do not introduce any text, letters, numbers, logos, labels, brands, screens, money or cards. All paper and packaging remain blank.
```

### Video: 1C

Requested duration: 9 s; resolution: 1080p; starting image: `kf-1C.jpg`.

```text
The shop owner concentrates on his open paper notebook. He points with his pen at the simple dashes in one column, moves the pen across to compare another column, and makes one short simple dash. He pauses thoughtfully, then continues comparing the columns. Very slow gentle camera push-in. Notebook markings remain simple abstract lines only. Continuous single shot, photorealistic grounded documentary cinematography. Preserve the exact identity, clothing and shop from the first frame. Natural realistic hands. The man remains silent with his mouth closed. No other people. Do not introduce any text, letters, numbers, logos, labels, brands, screens, money or cards. All paper and packaging remain blank.
```

### Image: kf-1B-calc-retry2

```text
Edit the reference image: keep exactly the same composition, hand, calculator, receipt paper, counter and background. Change only the calculator buttons so that every button is completely plain and blank, with uniform solid color and no printed characters, letters, numbers, plus signs, minus signs or any other symbols. Keep the raised physical button shapes. No text anywhere.
```

### Video: 1B-calc

Requested duration: 4 s; resolution: 1080p; starting image: `kf-1B-calc-retry2.jpg`.

```text
Overhead close-up. The man's index finger naturally presses several raised blank buttons on the physical desk calculator, one after another. The blank white receipt paper strip beside the calculator shifts very slightly. Subtle slow camera push-in. Keep all calculator buttons and the display completely blank throughout. Continuous single shot, photorealistic grounded documentary cinematography. Preserve the exact identity, clothing and shop from the first frame. Natural realistic hands. The man remains silent with his mouth closed. No other people. Do not introduce any text, letters, numbers, logos, labels, brands, screens, money or cards. All paper and packaging remain blank.
```

### Image: kf-1B-retry1

```text
Medium shot, the entire upper body and face of the shop owner clearly visible in the center-left of the frame. He stands beside a pale wooden grocery shelf and uses only his right hand to place a plain cream-colored unlabeled box into a large empty space on the shelf at chest height. His left arm hangs naturally at his side. The box is held just in front of the empty shelf space, not touching other objects. Several other plain solid-color boxes and glass jars of rice are on the shelves, with plenty of empty room. Eye-level camera, stable balanced composition. Use the reference image for the exact same man, facial features, hair, beard, navy collared shirt with rolled sleeves, and the same grocery shop with pale wood shelves, navy uprights, glass jars and plain boxes. Photorealistic vertical 9:16 cinematic documentary frame, natural daylight and fluorescent mix, subtle cool blue grade. Only this one person. No text, letters, numbers, symbols, labels, logos, brands, barcodes, screens, money or bank cards anywhere. Realistic anatomically correct hands.
```

### Video: 1B-retry1

Requested duration: 6 s; resolution: 1080p; starting image: `kf-1B-retry1.jpg`.

```text
The shop owner turns his gaze toward the shelf on the right and, using only his raised right hand, places the plain cream box down onto the empty part of the wooden shelf beside the glass jar. He releases the box and lowers his hand. His other arm remains down at his side. Exactly two hands, natural anatomy. Locked-off camera with a very subtle push-in. Keep the sleeves rolled up. Continuous single shot, photorealistic grounded documentary cinematography. Preserve the exact identity, clothing and shop from the first frame. Natural realistic hands. The man remains silent with his mouth closed. No other people. Do not introduce any text, letters, numbers, logos, labels, brands, screens, money or cards. All paper and packaging remain blank.
```

## Generation prompts — QA revision

### Revision image: kf-1B-restock-v2

```text
Medium documentary shot, eye level, wider framing showing the shop owner from head to knees. He stands on the left side of the frame facing a grocery shelf on the right. His head is around 22% from the top. He uses his right hand to hold a plain cream-colored cardboard grocery box just above an empty space on a pale wooden shelf at chest height, around 45% from the top. His left arm hangs naturally at his side. Other plain solid-color boxes and clear glass jars containing rice, chickpeas and red lentils sit on the shelves with generous gaps. The bottom third of the frame is simple pale wooden shelf front and lower cabinets, uncluttered. Use the reference image for exactly the same fictional Iranian man: about 40, short dark wavy hair, short dark beard, olive skin, plain dark navy collared button-up shirt with rolled sleeves. Same small modern Iranian neighborhood grocery shop: pale wood shelves, navy metal uprights, plain unbranded boxes, glass jars of rice and dried legumes, oranges. Photorealistic vertical 9:16 cinematic documentary still, 35mm lens, soft daylight mixed with neutral fluorescent light, subtle cool blue grade. Only one person. Natural relaxed anatomically correct hands. Absolutely no text, letters, numbers, symbols, labels, logos, brands, barcodes, screens with content, money or bank cards. All paper and packaging completely blank.
```

### Revision image: kf-1B-calc-v2

```text
Medium overhead three-quarter view of a light grey stone checkout counter in a small grocery shop. No people and no hands in the frame. In the upper-middle area, between 20% and 60% from the top, a plain physical dark-grey desktop calculator lies flat on the counter. Its LCD display is completely blank and dark, and all of its raised rubber keys are plain unmarked solid colors, light grey and dark grey. To the left and slightly above the calculator, four separate thin flat completely blank white paper receipt slips lie loosely scattered on the counter, with softly curled edges. A small clear glass jar of chickpeas and a few oranges are near the top edge. The lower third of the frame is mostly empty stone countertop. Use the reference image only for the shop's counter material, lighting and color palette. Photorealistic vertical 9:16 cinematic documentary still, 35mm lens, soft daylight mixed with neutral fluorescent light, subtle cool blue grade. Absolutely no text, letters, numbers, symbols, labels, logos, brands, barcodes, money or bank cards. All paper and packaging completely blank.
```

### Revision image: kf-1C-v2

```text
Grounded medium waist-up shot, three-quarter angle, camera slightly elevated. The shop owner stands behind the light stone checkout counter, looking thoughtfully down. His head is in the upper part of the frame, face around 25% from the top. His navy shirt fills the middle band of the image. In the lower portion, from 65% to 90% of the frame height, an already-open plain paper notebook lies flat on the counter, with only very faint, tiny, unreadable grey pencil column lines and abstract marks. A single plain black pen lies closed on the counter to the right of the notebook. His left hand rests calmly and naturally flat on the counter beside the notebook, and his right hand rests calmly beside the pen. Both hands are relaxed, clearly separated from each other and from the pen. No writing. Use the reference image for exactly the same fictional Iranian man: about 40, short dark wavy hair, short dark beard, olive skin, plain dark navy collared button-up shirt with rolled sleeves. Same small modern Iranian neighborhood grocery shop: pale wood shelves, navy metal uprights, plain unbranded boxes, glass jars of rice and dried legumes, oranges. Photorealistic vertical 9:16 cinematic documentary still, 35mm lens, soft daylight mixed with neutral fluorescent light, subtle cool blue grade. Only one person. Natural relaxed anatomically correct hands. Absolutely no text, letters, numbers, symbols, labels, logos, brands, barcodes, screens with content, money or bank cards. All paper and packaging completely blank.
```

### Revision image: kf-1A-v2

```text
Medium-wide three-quarter shot from the shopkeeper's side of the checkout counter. The shop owner's head is in the upper portion of the frame, his face centered around 22% from the top, looking slightly toward the open cash drawer. His torso fills the middle. In the lower half, a plain dark-grey rectangular cash drawer sits on top of the light stone counter; the drawer is visibly pulled open toward the camera, showing an empty dark interior. His right hand is already resting flat against the front panel of the open drawer, ready to push it closed. His left arm hangs down out of sight behind the counter. Beside the drawer, on the lower-left countertop, lie three separate thin, flat, completely blank white paper receipt slips, loosely overlapping and slightly curled at the edges. Clear separation between hand, drawer and paper. Camera slightly elevated so the open drawer is clearly readable. Use the reference image for exactly the same fictional Iranian man: about 40, short dark wavy hair, short dark beard, olive skin, plain dark navy collared button-up shirt with rolled sleeves. Same small modern Iranian neighborhood grocery shop: pale wood shelves, navy metal uprights, plain unbranded boxes, glass jars of rice and dried legumes, oranges. Photorealistic vertical 9:16 cinematic documentary still, 35mm lens, soft daylight mixed with neutral fluorescent light, subtle cool blue grade. Only one person. Natural relaxed anatomically correct hands. Absolutely no text, letters, numbers, symbols, labels, logos, brands, barcodes, screens with content, money or bank cards. All paper and packaging completely blank.
```

### Revision video: 1A-v2

Requested duration: 4 s; resolution: 1080p; starting image: `kf-1A-v2.jpg`.

```text
Starting immediately in the first instant, the shop owner uses his right hand to push the front of the open dark-grey cash drawer smoothly backward into its housing. The drawer visibly slides completely shut within the first second and stays closed. He then lifts his hand away and rests it on the counter, turning his head and lowering his eyes thoughtfully toward the loose thin flat white paper slips on the left side of the counter by 1.5 seconds. The paper slips remain lying flat and still on the counter. Locked-off camera. Continuous single shot, grounded photorealistic documentary cinematography. Preserve the exact person, navy shirt, shop, objects and composition from the first frame. The man remains silent, mouth closed, natural breathing. Exactly two anatomically correct hands. No other people. No text, letters, numbers, logos, labels, brands, money or cards appear. No cuts.
```

### Revision video: 1B-restock-v2

Requested duration: 4 s; resolution: 1080p; starting image: `kf-1B-restock-v2.jpg`.

```text
The shop owner looks at the shelf and smoothly places the plain cream grocery box down onto the wooden shelf to his right. He releases it and naturally lowers his right hand. His left arm stays relaxed at his side. Medium framing, slow subtle camera push-in. All other boxes and jars remain stationary. Continuous single shot, grounded photorealistic documentary cinematography. Preserve the exact person, navy shirt, shop, objects and composition from the first frame. The man remains silent, mouth closed, natural breathing. Exactly two anatomically correct hands. No other people. No text, letters, numbers, logos, labels, brands, money or cards appear. No cuts.
```

### Revision video: 1C-v2

Requested duration: 10 s; resolution: 1080p; starting image: `kf-1C-v2.jpg`.

```text
The shop owner calmly looks down at the already-open notebook, thinking. His eyes move slowly from one page to the other and he blinks naturally. Both hands remain resting calmly on the counter beside the notebook and the pen, with only minimal natural movement. The pen stays lying on the counter. He does not write or pick up the pen. The notebook pages and their existing faint marks remain unchanged. Locked-off camera with an extremely subtle slow push-in. Continuous single shot, grounded photorealistic documentary cinematography. Preserve the exact person, navy shirt, shop, objects and composition from the first frame. The man remains silent, mouth closed, natural breathing. Exactly two anatomically correct hands. No other people. No text, letters, numbers, logos, labels, brands, money or cards appear. No cuts.
```

### Revision image: kf-1B-calc-v2-retry1

```text
Edit the first reference image: keep the same grocery counter, lighting and composition style, but move the camera closer so the calculator and paper slips are larger and occupy the upper and middle portions. Replace every printed calculator key with a completely blank, smooth, solid-color keycap. The calculator has no printed characters whatsoever: every button is plain unmarked grey plastic, and its LCD screen is blank dark grey. The calculator is upright in the center of the image around 40% from the top. Four separate thin blank white paper receipt slips lie loosely beside it. No hands, no people. Leave the bottom third as empty counter. Photorealistic vertical 9:16 cinematic documentary still, 35mm lens, soft daylight mixed with neutral fluorescent light, subtle cool blue grade. Absolutely no text, letters, numbers, symbols, labels, logos, brands, barcodes, money or bank cards. All paper and packaging completely blank.
```

### Revision video: 1B-calc-v2

Requested duration: 4 s; resolution: 1080p; starting image: `kf-1B-calc-v2-retry1.jpg`.

```text
Slow, smooth cinematic dolly forward toward the plain desktop calculator and the loose thin blank paper receipt slips resting on the grocery counter. All objects remain completely stationary and physically unchanged. The calculator display and every key remain blank. No people or hands enter the frame. Continuous single medium shot, photorealistic documentary cinematography. No text, letters, numbers, logos or labels.
```

### Revision image: kf-1B-restock-v2-retry1

```text
Wide documentary shot of the grocery shop aisle, camera pulled far back. The entire shop owner is visible from head to knees on the left-center, and a complete section of shelving is visible in the center and right, with all action well inside the frame. The owner stands in three-quarter profile facing right, looking at the shelf. He holds a small plain cream cardboard grocery box in his right hand, close to his chest, just above a wide empty space on a wooden shelf located near the center of the image. The empty shelf space is clearly visible and extends across the middle of the frame. His left arm hangs relaxed at his side. Clear glass jars of rice, chickpeas and lentils and other plain boxes are on the upper shelves. His head is about 25% from the top, and the shelf action is about 45-55% from the top. Nothing important is near the right edge. Use the reference image for exactly the same fictional Iranian man: about 40, short dark wavy hair, short dark beard, olive skin, plain dark navy collared button-up shirt with rolled sleeves. Same small modern Iranian neighborhood grocery shop: pale wood shelves, navy metal uprights, plain unbranded boxes, glass jars of rice and dried legumes, oranges. Photorealistic vertical 9:16 cinematic documentary still, 35mm lens, soft daylight mixed with neutral fluorescent light, subtle cool blue grade. Only one person. Natural relaxed anatomically correct hands. Absolutely no text, letters, numbers, symbols, labels, logos, brands, barcodes, screens with content, money or bank cards. All paper and packaging completely blank.
```

### Revision video: 1B-restock-v2-retry1

Requested duration: 4 s; resolution: 1080p; starting image: `kf-1B-restock-v2-retry1.jpg`.

```text
Completely static locked-off tripod camera, no panning, no zoom. Starting immediately, the shop owner looks down at the shelf and gently lowers the small cream box straight down onto the empty wooden shelf directly in front of him, in the center of the frame. He sets the box down within one second, releases it, and withdraws his hand naturally toward his body. The box remains fully visible in the center of the frame on the shelf. His other arm stays relaxed at his side. All other objects remain stationary. Continuous single shot, grounded photorealistic documentary cinematography. Preserve the exact person, navy shirt, shop, objects and composition from the first frame. The man remains silent, mouth closed, natural breathing. Exactly two anatomically correct hands. No other people. No text, letters, numbers, logos, labels, brands, money or cards appear. No cuts.
```

### Revision image: kf-1B-restock-v2-retry2

```text
Medium-wide frontal documentary shot. The shop owner stands behind and slightly to the left of a long horizontal pale wooden grocery shelf that runs across the entire width of the image at chest height, about 55% from the top. The camera faces the shelf directly. The owner's head is in the upper-left center, around 30% from the top, and he looks down toward the shelf. A plain cream cardboard grocery box is already standing upright on that wooden shelf, directly in front of the owner near the center of the frame. His right hand rests gently against the left side of the box, about to slide it a short distance to the right. To the right of the box there is a short empty gap, followed by a clear glass jar of rice and a plain navy box standing on the same shelf. His left hand is out of view behind the shelf. The shelf is clearly solid and supports the box. No counter in the foreground. Use the reference image for exactly the same fictional Iranian man: about 40, short dark wavy hair, short dark beard, olive skin, plain dark navy collared button-up shirt with rolled sleeves. Same small modern Iranian neighborhood grocery shop: pale wood shelves, navy metal uprights, plain unbranded boxes, glass jars of rice and dried legumes, oranges. Photorealistic vertical 9:16 cinematic documentary still, 35mm lens, soft daylight mixed with neutral fluorescent light, subtle cool blue grade. Only one person. Natural relaxed anatomically correct hands. Absolutely no text, letters, numbers, symbols, labels, logos, brands, barcodes, screens with content, money or bank cards. All paper and packaging completely blank.
```

### Revision video: 1B-restock-v2-retry2

Requested duration: 4 s; resolution: 1080p; starting image: `kf-1B-retry1.jpg`.

```text
Static locked-off camera. The shop owner immediately turns his gaze down to the cream box and gently sets it down onto the wooden shelf directly beneath it, beside the glass jar. The box stays fully inside the frame. By the first second the box is resting upright on the shelf. He releases the box and slowly lowers his hand away. The box remains stationary on the shelf. His other arm stays down. The camera does not pan or move. Continuous single shot, grounded photorealistic documentary cinematography. Preserve the exact person, navy shirt, shop, objects and composition from the first frame. The man remains silent, mouth closed, natural breathing. Exactly two anatomically correct hands. No other people. No text, letters, numbers, logos, labels, brands, money or cards appear. No cuts.
```

## Generation prompts — take 3

### Take 3 image: kf-1A-v3

Aspect ratio: 9:16; reference image: `ref-owner.jpg`.

```text
Vertical 9:16 photorealistic cinematic commercial film still, close-up side three-quarter view looking slightly downward at a modern Iranian neighborhood grocery checkout counter. In the lower half of the frame, a plain matte dark-grey cash drawer sits on the speckled grey stone counter, and its drawer is CLEARLY PULLED HALFWAY OPEN toward the left foreground. The side profile makes the extended drawer unmistakable: a large visible gap between the drawer front and the main housing, open empty dark compartments visible from above. The drawer is completely empty, no money. Beside it on the right lie three separate loose, thin, slightly curled blank white paper receipt slips. In the upper part of the frame, softly out of focus, the same Iranian shop owner from the reference image is partially visible: only his dark navy collared shirt torso at the top edge, his head above the frame, standing behind the counter. Background shows blurred navy metal shelves with glass jars of rice and beans and plain unbranded boxes. No hands or fingers anywhere in the frame. Natural daylight mixed with soft fluorescent light, grounded documentary realism, shallow depth of field. Absolutely no text, letters, numbers, labels, logos, screens, or currency.
```

### Take 3 image: kf-1C-owner-v3

Aspect ratio: 9:16; reference image: `ref-owner.jpg`.

```text
Vertical 9:16 photorealistic cinematic chest-up portrait of exactly the same Iranian shop owner as in the reference image: same face, dark wavy hair, short beard, plain dark navy collared shirt. He stands behind the counter of the same modern Iranian grocery shop. His head is in the upper third of the vertical frame, with a little headroom above it. He looks thoughtfully downward toward the counter below the frame, reflective and calm, mouth closed. Tight chest-up framing: the bottom edge of the image cuts across his chest, and both arms and hands are completely outside and below the frame. No hands, wrists, or fingers visible anywhere. Softly blurred background of navy metal shelves, glass jars of grains and beans, and plain unbranded boxes. Natural daylight mixed with soft fluorescent light, shallow depth of field, grounded documentary realism. Absolutely no text, letters, numbers, labels, logos, or screens.
```

### Take 3 image: kf-1B-shelves-v3

Aspect ratio: 9:16; reference image: `ref-owner.jpg`.

```text
Vertical 9:16 photorealistic crisp cinematic commercial film still inside a modern Iranian neighborhood grocery store. Angled perspective along neatly arranged grocery shelves with subtle navy blue metal uprights and light wooden shelf boards. Every item rests firmly and stably on a shelf: rows of clear glass jars filled with white rice, chickpeas, red lentils, green split peas and dried beans, alternating with plain matte cardboard boxes in beige, cream, muted blue and navy, and a few fresh oranges in a wooden crate. Beautiful orderly depth and parallax layers, natural daylight from a window mixed with soft fluorescent ceiling light, high-end commercial cinematography, sharp details. Completely empty shop aisle: no people, no hands, no floating objects. All packaging and jars are completely unbranded and plain, absolutely no text, letters, numbers, price tags, labels, barcodes, logos, or screens.
```

### Take 3 image: kf-1C-notebook-v3

Aspect ratio: 9:16; reference image: `ref-owner.jpg`.

```text
Vertical 9:16 photorealistic cinematic commercial film still, angled overhead tabletop view of an open plain paper notebook lying flat on a speckled grey stone counter in a modern Iranian grocery shop. The notebook occupies the upper and central area, with the lower third showing the countertop. On the cream pages are only very faint, abstract, unreadable hand-drawn pencil column lines and tiny indistinct pencil tick marks; no actual writing, no letters, no digits. A plain dark navy pen lies diagonally across the right page. Beside the notebook, toward the upper right, lie three loose thin blank white paper receipt slips. Soft natural daylight and fluorescent light, shallow depth of field, subtle navy accents, grounded high-end documentary cinematography. No people, no hands, no fingers. Absolutely no readable text, numbers, logos, labels, screens, or money.
```

### Take 3 video: 1B-shelves-v3

Requested duration: 5 s; resolution: 1080p; starting image: `kf-1B-shelves-v3.jpg`.

```text
Smooth cinematic camera dolly moving laterally along the grocery shelves from left to right, with gentle natural parallax. Crisp high-end commercial cinematography, natural daylight and fluorescent light. All glass jars, boxes and oranges remain completely stationary and firmly resting on their shelves. No objects move or float. No people and no hands enter the frame. Keep all packaging plain and unbranded. No text, logos, labels, or screens. Single continuous shot.
```

### Take 3 video: 1C-notebook-v3

Requested duration: 5 s; resolution: 1080p; starting image: `kf-1C-notebook-v3.jpg`.

```text
Clean cinematic slow camera push-in toward the open notebook on the counter, maintaining the angled overhead view. Only the camera moves. The notebook, plain dark pen and loose blank receipt slips remain completely still and unchanged. Faint pencil marks stay faint and unreadable. No people, no hands or fingers enter the frame at any time. No text, numbers, logos or screens appear. Single continuous shot.
```

### Take 3 image: kf-1C-owner-v3-retry1

Aspect ratio: 9:16; reference image: `ref-owner.jpg`.

```text
Vertical 9:16 photorealistic cinematic chest-up portrait of exactly the same Iranian shop owner as in the reference image: same face, dark wavy hair, short beard, plain dark navy collared shirt. He stands behind the counter in the same modern Iranian grocery shop. Composition: his entire head and face are positioned high in the upper third of the image, with only a small margin above his hair; his chin ends well above the middle of the image. His navy shirt and chest fill the middle and lower portions. He looks thoughtfully downward toward a notebook on the counter below the frame, reflective and calm, mouth closed. The bottom edge cuts across his chest. Both arms and hands are completely outside the frame. No hands, wrists, or fingers visible. Softly blurred background of navy metal shelves, glass jars of grains and beans, and plain unbranded boxes. Natural daylight mixed with soft fluorescent light, shallow depth of field. Absolutely no text, letters, numbers, labels, logos, or screens.
```

### Take 3 image: kf-1A-v3-retry1

Aspect ratio: 9:16; reference image: `ref-owner.jpg`.

```text
Vertical 9:16 photorealistic cinematic commercial film still. High-angle close-up of a modern Iranian neighborhood grocery checkout counter, speckled grey stone. The lower portion of the frame, from about two-thirds down, is occupied by a plain matte dark-grey cash drawer sitting directly on the counter. Viewed from a side three-quarter angle, the cash drawer is CLEARLY PULLED HALFWAY OPEN: its front panel extends far out from the housing, revealing empty dark compartments. No money inside. Beside the drawer lie three separate loose thin blank white paper receipt slips. The upper third shows the blurred dark navy collared shirt of the Iranian shop owner from the reference image, standing behind the counter, his head cut off above the top edge. Blurred background shelves with glass jars of grains and plain boxes. No hands or fingers visible. Natural daylight mixed with fluorescent light, grounded documentary realism. Absolutely no text, letters, numbers, labels, logos, screens, or currency.
```

### Take 3 video: 1A-v3

Requested duration: 5 s; resolution: 1080p; starting image: `kf-1A-v3-retry1.jpg`.

```text
Immediate action from the very first frame: the open dark-grey cash drawer is pushed smoothly and naturally closed. Starting at 0.0 seconds, the extended drawer slides straight back into its housing and is completely shut by 1.0 second. The drawer remains fully closed afterward. The push comes from off-screen; no hands or fingers are visible. Immediately after the drawer closes, between 1.0 and 2.2 seconds, the camera gently tilts upward to reveal the face of the Iranian shop owner in the dark navy collared shirt, a man in his thirties with dark wavy hair and a short beard. He looks thoughtfully downward at the loose blank paper receipt slips on the counter. Keep the receipts blank and stationary. No hands, no fingers, no money, no text, no logos, no screens. Single continuous cinematic shot, realistic motion.
```

### Take 3 image: kf-1C-owner-v3-retry2

Aspect ratio: 9:16; reference image: `ref-owner.jpg`.

```text
Vertical 9:16 photorealistic cinematic medium portrait, framed from head to chest, of exactly the same Iranian shop owner as in the reference image: same face, dark wavy hair, short beard, plain dark navy collared shirt. He stands behind the counter of the same modern Iranian grocery shop. Use a wider medium framing so that his head is relatively small: the top of his hair is near 12 percent from the top, and his chin is near 38 percent from the top. His entire face must be in the upper 40 percent of the image. His shoulders and chest extend down through the lower part of the frame. He looks thoughtfully downward toward a notebook on the counter, reflective, mouth closed. Both hands and wrists are completely below the bottom edge of the frame; no hands or fingers visible. Softly blurred background of navy metal shelves, glass jars of grains and beans, and plain unbranded boxes. Natural daylight mixed with soft fluorescent light. Absolutely no text, letters, numbers, labels, logos, or screens.
```

### Take 3 video: 1C-owner-v3

Requested duration: 5 s; resolution: 1080p; starting image: `kf-1C-owner-v3-retry2.jpg`.

```text
The same Iranian shop owner in his dark navy collared shirt stands calmly behind the grocery counter, looking thoughtfully downward toward the notebook on the counter as he reflects. Subtle natural breathing, a gentle blink, and a very slight movement of his eyes across the notebook. His mouth stays closed. Very slow, stable cinematic camera push-in, keeping his face in the upper half of the frame. His hands and wrists remain completely below the bottom edge of the frame throughout. No hands or fingers appear. Consistent face and clothing. No text, logos, or screens. Single continuous realistic shot.
```

## Generation prompts — take 4

### Take 4 image: kf-1A-v4

Aspect ratio: 9:16; reference image: `ref-owner.jpg`.

```text
Photorealistic vertical 9:16 cinematic documentary starting frame, same Iranian neighborhood grocery store and same man as the reference. The camera is angled downward toward the grocery counter. Centered in the frame, fully visible and not cut off by any edge, is a rigid completely CLOSED plain dark-grey rectangular cash drawer. Directly beside and slightly in front of it lies a loose stack of several thin, slightly separated, completely blank white paper receipt slips. These objects fill most of the frame from the upper area to the lower area. At the very top of the frame, behind the counter, only the dark navy collared shirt of the shop owner is visible; his face is above the frame. No hands, no fingers, no arms on the counter, no other people. Soft natural daylight, shallow depth of field, crisp commercial cinematography. No text, logos, numbers, labels, or writing.
```

### Take 4 video: 1A-v4

Requested duration: 5 s; resolution: 1080p; starting image: `kf-1A-v4.jpg`.

```text
Crisp, smooth cinematic documentary shot in an Iranian neighborhood grocery store. The camera begins moving immediately from the first frame: a smooth, continuous upward tilt with a gentle dolly, starting on the close-up of the closed plain dark-grey cash drawer and the loose stack of blank white paper receipts on the counter. Within the first two seconds, the camera reveals the thoughtful Iranian shop owner standing behind the counter: a man in his late thirties with dark wavy hair, short dark beard and mustache, wearing a dark navy collared shirt, looking down at the receipt stack with a calm, contemplative expression. He remains mostly still, with only natural breathing and a subtle blink. The cash drawer stays completely closed, rigid and motionless throughout; it never opens, closes, slides or changes shape. The receipts remain stationary. No hands, fingers or other people are visible at any time; the owner's hands stay hidden below the counter. Soft natural daylight, realistic commercial cinematography, one continuous shot. No text, logos, numbers or writing.
```
