# Concept 02 — قفسه می‌گه هست؛ انبار می‌گه نیست؟

- Run date: 2026-12-28
- Status: Prototype for managerial review. Not published to Instagram.
- Version: v01

## Original repository prompt

Source: `concepts/02-inventory-mismatch/prompt.md`

Produce a 22-second vertical 9:16 realistic educational micro-story in an everyday Iranian supermarket aisle and stock area. In the first two seconds, a worker notices an unexpected empty shelf slot; close-up on the empty slot and expression. Cut to the stockroom with generic cartons, paper count sheets with unreadable markings, then practical barcode scanning and physical counting. Maintain the same adult worker, lighting, aisle and generic packaging. End on neatly organized stock with negative space for post-added CTA. Use authentic documentary shots, light handheld motion, cool neutral color grading and natural retail ambient sound. No third-party trademarks, no customer identities, no fabricated UI, no generated Persian lettering, no inaccurate claims or music. Subtitle the exact brief in post.

## Original repository brief and script

Source: `concepts/02-inventory-mismatch/brief.md`

### قفسه می‌گه هست؛ انبار می‌گه نیست؟

- Objective: surface a recognizable stock-counting problem.
- Audience: grocery, supermarket and inventory teams.
- Format: realistic micro-story, 22 seconds.
- Hook (0–2s): clerk reaches for a product in an almost empty shelf space, surprised. Subtitle: «موجودی درست حساب شده؟»
- 2–9s: split sequence of shelves and paper count; two unbranded boxes where a more crowded shelf had been. Narration: «گاهی موجودی ثبت‌شده با چیزی که واقعاً روی قفسه هست فرق داره.»
- 9–16s: close-up of a handheld barcode scanner and employee counting stock, no software results shown. Narration: «شمارش منظم و ثبت دقیق، جلوی خیلی از اختلاف‌ها رو می‌گیره.»
- 16–22s: orderly shelf. Narration: «شما انبارگردانی رو دستی انجام می‌دید یا دیجیتال؟» End: «دستی یا دیجیتال؟»
- Status: general educational concept.

## Original caption

Source: `concepts/02-inventory-mismatch/caption.md`

اختلاف موجودی همیشه از قفسه شروع نمی‌شه.
ثبت درست و شمارش منظم به شناخت وضعیت واقعی کالاها کمک می‌کنه.
شما انبارگردانی رو دستی انجام می‌دید یا دیجیتال؟

## Final script and storyboard

| Final time | Visual | Source plate | Persian on-screen text |
| --- | --- | --- | --- |
| 0.0–2.5 s | Clerk reaches toward an almost empty shelf slot and reacts with surprise. | 2A, take 2, 1.0–3.5 s | موجودی درست حساب شده؟ |
| 2.5–9.0 s | Same worker in the stockroom checks a paper clipboard and looks at two plain cartons on a metal rack. | 2B, take 1, 0.0–6.5 s | گاهی موجودی ثبت‌شده با چیزی که واقعاً روی قفسه هست فرق داره. |
| 9.0–16.0 s | Worker scans a plain carton with a screenless handheld scanner, then physically counts cartons. | 2C, take 1, 0.0–7.0 s | شمارش منظم و ثبت دقیق، جلوی خیلی از اختلاف‌ها رو می‌گیره. |
| 16.0–19.0 s | Slow camera movement across neatly organized, stocked supermarket shelves. | 2D, take 2, 0.0–3.0 s | شما انبارگردانی رو دستی انجام می‌دید یا دیجیتال؟ |
| 19.0–22.0 s | Same closing shot continues; end title card held for 3 seconds. | 2D, take 2, 3.0–6.0 s | دستی یا دیجیتال؟ |

The SRT contains all five text segments, including the end title card. All shots are joined with hard cuts at normal speed.

## Tools and models

- Reference stills: GenerateImage, 9:16. The tool did not disclose the image model name or version.
- Video plates: GenerateVideo, Grok Imagine, image-to-video, requested 1080p and 9:16. Actual plates are 1088×1920 at 24 fps.
- Editing and audio: FFmpeg / FFprobe; Python with NumPy for original synthesized audio.
- Typography: Pillow with libraqm, Vazirmatn Bold and ExtraBold, `direction="rtl", language="fa"`. Translucent navy #0F1E3A panels, white #FFFFFF text, blue #2563EB accent. All overlay panels are within x=110–970 and y=260–1520.
- Export: libx264, yuv420p, CRF 20, maxrate 3800k, bufsize 7600k, faststart; AAC 128 kb/s. Cool neutral grading with slightly reduced saturation.

## Generation prompts used

### 2A — first take

Immediately, within the first half second, the supermarket clerk reaches into the empty shelf space to find a missing product. He stops, raises his eyebrows and shows a clear natural surprised expression, looking at the empty gap. Keep his face and the empty shelf clearly visible. Realistic documentary footage, light natural handheld camera motion, cool neutral fluorescent lighting, continuous single shot. Keep the same man, clothing and objects consistent. Natural anatomically correct hands. No speech. No text, letters, numbers, labels, logos, signs, screens or watermarks appear at any time.

### 2A — second take (used)

The clerk immediately reaches past the blue box into the empty shelf space without touching or moving any object. Within the first second he stops and reacts with clear surprise: eyebrows raised, eyes widened, looking at the empty shelf. He holds that surprised expression. All boxes and products remain completely unchanged and stationary. The blue box stays closed. Realistic documentary footage, light natural handheld camera motion, cool neutral fluorescent lighting, continuous single shot. Keep the same man, clothing and objects consistent. Natural anatomically correct hands. No speech. No text, letters, numbers, labels, logos, signs, screens or watermarks appear at any time.

### 2B (used)

The worker looks down at the white paper on his clipboard and checks it, making a small movement with his hand near the paper. He then looks up at the two brown cardboard boxes on the metal rack and gently slides one carton a few centimeters along the shelf. He looks back down at the paper thoughtfully. Realistic documentary footage, light natural handheld camera motion, cool neutral fluorescent lighting, continuous single shot. Keep the same man, clothing and objects consistent. Natural anatomically correct hands. No speech. No text, letters, numbers, labels, logos, signs, screens or watermarks appear at any time.

### 2C (used)

Close documentary shot. The worker holds the plain black screenless barcode scanner toward the side of the brown cardboard box and scans it during the first two seconds. He then lowers the scanner and physically counts the cartons by moving his other hand from one carton to the next, touching each carton in sequence. Slow gentle camera push-in emphasizing the scanner and hands. Realistic documentary footage, light natural handheld camera motion, cool neutral fluorescent lighting, continuous single shot. Keep the same man, clothing and objects consistent. Natural anatomically correct hands. No speech. No text, letters, numbers, labels, logos, signs, screens or watermarks appear at any time.

### 2D — first take

Smooth, slow, gentle camera push forward down the supermarket aisle, revealing the neatly organized stocked shelves. The large blank pale wall remains in the upper portion. All packages stay stationary and unchanged. Realistic documentary footage, very light handheld motion, cool neutral lighting. No people. No text, letters, numbers, labels, logos, signs, screens or watermarks appear.

### 2D — second take (used)

Smooth slow lateral camera slide to the right across the neatly organized supermarket shelves, very gentle handheld documentary motion. All grocery products remain stationary. The empty middle shelf area remains clean negative space. Cool neutral lighting, realistic commercial cinematography, continuous shot. No people, no text, no letters, no numbers, no labels, no logos, no screens.

## Generation history and limitations

- Six video generations were made: four initial plates and two retries. No generation request returned an error.
- Initial aisle reference showed a very sparsely stocked store. A second aisle reference was generated, but it remained similarly sparse. The opening therefore looks more depleted than a typical supermarket aisle.
- Initial stockroom reference showed the back of a dark clipboard, which could be mistaken for a tablet. It was replaced before video generation with a reference clearly showing a paper clipboard.
- 2A take 1: the surprise occurred late, and the blue box changed into an open box. Take 2 keeps the box unchanged. The later portion of take 2 (1.0–3.5 s) was used so the surprise is visible within the first two seconds.
- 2D take 1: clean, but the aisle looked sparse and warehouse-like. Take 2 uses a closer, fuller shelf and is the version used. As the camera moves, additional products enter the initially empty middle shelf, reducing the negative space; the end card remains clearly readable.
- 2B and 2C were used from their first takes.
- The second segment is one continuous stockroom shot rather than a separate cut between the sales-floor shelf and the stockroom.
- The footage is AI-generated. The worker and lighting are consistent across the reviewed shots, but the environments are generic and do not show distinctive Iranian signage, partly because generated lettering was excluded. Packaging is plain and unbranded.
- In 2C, the scanner is held very close to the carton, and the camera push-in partially crops the worker's face later in the shot. No scanner display is visible.
- Reference images were generated at 720×1280 and animated into 1088×1920 video. Source plates were cropped by 8 horizontal pixels and converted from 24 fps to 30 fps by frame duplication.
- The closing shot was generated from a separate reference image to obtain a fuller shelf; its lighting and packaging remain consistent with the earlier shots.

## Audio

Original audio synthesized with Python/NumPy: quiet supermarket room tone, soft cardboard and paper movement, one barcode scanner beep at 10.5 s, counting taps, and a gentle shelf placement sound. No music and no voiceover. All audio embedded in the generated video plates was discarded. The final audio was checked by decoding and measuring loudness (approximately -29 LUFS integrated, true peak -11.6 dBFS).

## Review

Each generated plate was reviewed through extracted frames. The final export was fully decoded, and frames sampled every 0.5 seconds across the full 22 seconds were inspected, along with seven full-size verification frames and the cover. Reviewed frames show no third-party logos, readable generated text or numbers, customer identities, or software interfaces. Persian text is connected and reads right to left. This was a sampled visual review, not a manual inspection of every individual frame.

## Final ffprobe output

```json
{
    "programs": [

    ],
    "stream_groups": [

    ],
    "streams": [
        {
            "index": 0,
            "codec_name": "h264",
            "profile": "High",
            "codec_type": "video",
            "width": 1080,
            "height": 1920,
            "sample_aspect_ratio": "1:1",
            "display_aspect_ratio": "9:16",
            "pix_fmt": "yuv420p",
            "r_frame_rate": "30/1",
            "avg_frame_rate": "30/1",
            "duration": "22.000000",
            "bit_rate": "3697681",
            "nb_read_frames": "660"
        },
        {
            "index": 1,
            "codec_name": "aac",
            "profile": "LC",
            "codec_type": "audio",
            "sample_rate": "48000",
            "channels": 2,
            "channel_layout": "stereo",
            "r_frame_rate": "0/0",
            "avg_frame_rate": "0/0",
            "duration": "22.000000",
            "bit_rate": "127918",
            "nb_read_frames": "1032"
        }
    ],
    "format": {
        "format_name": "mov,mp4,m4a,3gp,3g2,mj2",
        "duration": "22.000000",
        "size": "10546442",
        "bit_rate": "3835069"
    }
}
```

## SHA-256

- `video-v01.mp4`: 10,546,442 bytes; SHA-256 `46f5166e13bd32756178f40b4bc8559142a73d048023b51bd5080b774f23268f`
- `cover-v01.png`: 1,642,056 bytes; SHA-256 `13152227f36996291f1e87f44583950025f14be793fddce1227798c54fccbcce`
- `subtitles-v01.srt`: 542 bytes; SHA-256 `bfe5f71ebcb1c30eda422908a29f7b4d98d25b365149e040cd302d6a64672086`
