# Concept 04 — سه سؤال پیش از ورود فروشگاه به کالابرگ

- Status: Prototype for managerial review. Not published to Instagram.
- Run date: 2026-12-28 (UTC)
- Version: v01
- Source: `metasina3/qtaraz-media-lab`, `concepts/04-voucher-questions/`

## Original prompt

Source: `concepts/04-voucher-questions/prompt.md`

```text
Create clean vertical 9:16 25-second educational footage for Iranian retail owners. Start with a realistic grocery shop counter and an adult owner considering their options, no visible branded POS or card numbers. Transition into three clearly separated abstract editorial visuals: an anonymous shop registration clipboard, a generic scanner and neutral equipment silhouette, then a blank receipt with simple status shapes. Keep neutral navy, white, and restrained blue accents; use crisp visual hierarchy and generous negative space. No invented government or payment logos, no claim of acceptance, no real voucher transaction, no branded product UI, no readable private information. Do not generate any Persian text in the images; add the exact question cards, subtitles and CTA from the brief after render. Use light original sound effects or room tone only. The video asks questions, not unverified answers.
```

## Original script and storyboard

Source: `concepts/04-voucher-questions/brief.md`. The repository stores the original script and storyboard together in this brief.

# سه سؤال پیش از ورود فروشگاه به کالابرگ

- Objective: encourage shop owners to ask the right questions; do not answer regulatory questions without verified, current official information.
- Format: 25-second clean educational explainer, 9:16.
- 0–3s: shop owner beside counter; subtitle «فروشگاه‌داری و درباره کالابرگ سؤال داری؟»
- 3–9s: illustrative card 1: «شرایط پذیرندگی چیه؟»
- 9–15s: illustrative card 2: «چه تجهیزاتی لازمه؟»
- 15–21s: illustrative card 3: «ثبت و پیگیری تراکنش چطور انجام می‌شه؟»
- 21–25s: close with «قبل از اقدام، ضوابط روز و منابع رسمی رو بررسی کن.» CTA: «کدوم سؤال رو بیشتر داری؟»
- No demonstration of voucher purchase, approval, card details, or actual service functionality.
- Verify current official rules outside this creative draft before producing any answers.

## Original caption

Source: `concepts/04-voucher-questions/caption.md`

قبل از تصمیم‌گیری برای کالابرگ در فروشگاه، درباره شرایط پذیرندگی، تجهیزات و فرایند ثبت تراکنش سؤال کنید و ضوابط روز را از منابع رسمی بررسی کنید.
بیشتر درباره کدام موضوع سؤال دارید؟

## Executed storyboard

| Final time | Visual | On-screen Persian text |
| --- | --- | --- |
| 0.0–3.0s | 4A, source 2.0–5.0s: thoughtful adult shop owner beside an Iranian grocery counter | فروشگاه‌داری و درباره کالابرگ سؤال داری؟ |
| 3.0–9.0s | 4B, source 0.0–6.0s: floating navy and white clipboard | سؤال ۱ — شرایط پذیرندگی چیه؟ |
| 9.0–15.0s | 4C, source 0.0–6.0s: unbranded handheld barcode scanner and geometric forms | سؤال ۲ — چه تجهیزاتی لازمه؟ |
| 15.0–21.0s | 4D retry 1, source 0.0–6.0s: white paper receipt with abstract geometric shapes | سؤال ۳ — ثبت و پیگیری تراکنش چطور انجام می‌شه؟ |
| 21.0–25.0s | 4D retry 1, source 6.0–10.0s: receipt settles on the navy and white studio surface | قبل از اقدام، ضوابط روز و منابع رسمی رو بررسی کن. / کدوم سؤال رو بیشتر داری؟ |

The video asks questions and advises checking current official sources. It gives no regulatory answers and shows no voucher transaction, approval, payment card, or software interface.

## Tools and models

- GenerateImage: four original 9:16 starting images, 720×1280. The image tool did not report a specific model name or version.
- GenerateVideo: Grok Imagine image-to-video, requested resolution 1080p, aspect ratio 9:16. The tool did not report a more specific model version.
- Pillow 13.0.0 with libraqm (True): Persian typography using Vazirmatn Bold and ExtraBold, rendered with `direction="rtl", language="fa"`.
- Python and NumPy: original audio synthesis and frame compositing.
- FFmpeg / FFprobe 7.1.6: extraction, encoding, and technical verification.
- Encoding: libx264, yuv420p, CRF 20, maxrate 3800k, bufsize 7600k, faststart; AAC 128 kb/s.

## Final ffprobe specifications

| Property | Value |
| --- | --- |
| Container | mov,mp4,m4a,3gp,3g2,mj2 |
| Duration | 25.000000 s |
| File size | 6516192 bytes (6.52 MB) |
| Overall bitrate | 2085181 bit/s |
| Video | h264 (High), 1080×1920, 9:16 |
| Pixel format / color | yuv420p, bt709, tv |
| Frame rate | 30/1 (30/1 average) |
| Video frames | 750 |
| Video duration | 25.000000 s |
| Video bitrate | 1947700 bit/s |
| Audio | aac (LC), 48000 Hz, 2 channels (stereo) |
| Audio duration | 25.000000 s |
| Audio bitrate | 128181 bit/s |
| Faststart | Verified: moov precedes mdat |
| Cover | 1080×1920 PNG |
| Video SHA-256 | a35d4a032c26b9946a7d078c13af2c0cbff9b35a7fb6f61d9362b8a858c207c8 |

## Audio

Original synthesized room tone made from filtered noise, with non-musical filtered-noise whooshes and short dry clicks at 3.0, 9.0, 15.0, and 21.0 seconds. No music and no voiceover. All audio embedded in the generated video plates was discarded.

```text
Summary:

  Integrated loudness:
    I:         -32.1 LUFS
    Threshold: -42.1 LUFS

  Loudness range:
    LRA:         1.2 LU
    Threshold: -52.0 LUFS
    LRA low:   -32.7 LUFS
    LRA high:  -31.5 LUFS

  True peak:
    Peak:      -16.2 dBFS
size=N/A time=00:00:25.00 bitrate=N/A speed= 194x
```

## Generation log, retries, and limitations

- Four initial images and five video generations were completed. No generation tool returned an error.
- 4A, 4B, and 4C: first video generation retained; no retries.
- 4D: one retry. The first receipt plate was compliant but the paper rose high into the upper part of the frame, where the third question card needed to sit. The replacement kept the receipt in the lower half and was used for both the third question and the closing.
- The replacement receipt plate introduced a few additional neutral geometric spheres and bars around the plinth. These contain no text or symbols.
- The scanner rotates more than requested and is briefly seen from behind, making it less recognizable for a moment. The clipboard also overlaps some of its adjacent decorative bars during its movement. Both plates remain free of visible branding and text.
- 4B and 4C were scaled down and repositioned in post to separate the objects from the question cards.
- Generated plates were 1088×1920 at 24 fps. They were center-cropped by 4 pixels on each side to 1080×1920 and converted to 30 fps by frame duplication; this does not create additional native motion detail.
- The footage is AI-generated. The shop and shopkeeper are fictional.
- Review method: individual extracted frames from every generated plate, six full-size frames from the final export, half-second contact sheets covering the final timeline, and the cover were visually inspected. The complete final file was decoded with FFmpeg without errors. This was a sampled visual review, not a manual inspection of every individual frame. Audio was checked through its synthesis and technical measurements rather than direct listening.

## Generation prompts used

### Plate 4A

Image prompt:

> Photorealistic vertical commercial cinema still, authentic Iranian neighborhood grocery shop. A fictional middle-aged Iranian man with short dark hair and a neat graying beard, wearing a plain dark navy sweater over a white collared shirt, stands beside a clean wooden counter. Medium shot, his face in the upper-middle of the frame. He looks thoughtfully toward the counter, one hand resting naturally on the counter, considering a decision. Behind him, shelves hold glass jars of dried legumes, saffron, rice, fresh fruit and plain unbranded solid-color boxes. A small Persian glass tea cup and a woven basket of fresh pomegranates on the counter. Natural warm window light mixed with soft cool daylight, shallow depth of field, premium cinematic photography, 50mm lens. Absolutely no text, no letters, no numbers, no signs, no logos, no labels, no payment terminals, no cards, no screens. Leave the lower third relatively uncluttered for subtitles.

Video prompt (5 seconds):

> Realistic cinematic commercial shot. The thoughtful adult shop owner gently taps his fingers once on the wooden counter, then slowly lifts his gaze from the counter toward the middle distance with a contemplative expression. Natural subtle breathing and blinking, anatomically natural hands. Slow gentle camera push-in begins immediately. Preserve the unbranded grocery shop. No speech, no text, no logos, no new objects.

### Plate 4B

Image prompt:

> Premium minimal editorial 3D studio render, vertical composition. Seamless matte off-white studio background. In the lower-middle of the frame, centered around two-thirds down the image, a single anonymous dark navy clipboard floats at a slight angle, holding a thick matte white paper sheet. On the paper are only three simple abstract rows: each row has a small geometric rounded square and one plain horizontal embossed line. A few small navy and restrained electric-blue rounded bars and a simple three-dimensional check-mark shape float beside the clipboard. The entire clipboard and shapes occupy only the area between 48% and 82% of the image height, with wide margins on left and right. The top 45% is completely empty clean off-white negative space. Soft diffused studio lighting, delicate soft shadows, tactile matte materials, crisp sculptural forms. No text, no letters, no numbers, no logos, no symbols resembling writing.

Video prompt (6 seconds):

> The navy and white clipboard floats and tilts very gently in slow motion, while the small geometric bars and check shape drift subtly beside it. Locked-off camera, minimal editorial studio. Keep all objects in the same lower-middle area and preserve the empty upper background. Preserve the matte design. No text, no logos, no new objects.

### Plate 4C

Image prompt:

> Premium minimal editorial 3D studio render, vertical composition. Seamless deep dark navy studio background. In the lower-middle of the frame, centered around two-thirds down the image, a generic unbranded matte-white handheld barcode scanner floats at a three-quarter angle, clearly recognizable pistol-grip shape with a dark glass scanning window. Beside and behind it are neutral abstract geometric hardware silhouettes: a simple dark navy rounded rectangular block, a white cylindrical pedestal, and a small matte navy arch. Restrained electric-blue rim lighting traces the edges, soft white key light, soft shadows. All objects occupy only the area between 48% and 82% of the image height, with wide margins on left and right. The top 45% is completely empty clean dark navy negative space. Tactile matte materials, crisp sculptural forms. No screens, no keypads, no cards, no barcodes, no text, no letters, no numbers, no logos.

Video prompt (6 seconds):

> The unbranded matte-white handheld barcode scanner floats and rotates very slightly in slow motion above the geometric pedestals. Restrained electric-blue rim light glides subtly along its edges. Locked-off camera, minimal dark navy studio. Keep all objects in the lower-middle area and preserve the empty upper background. No screens, no cards, no text, no logos, no new objects.

### Plate 4D

Image prompt:

> Premium minimal editorial 3D studio render, vertical composition. A clean dark navy studio surface with a low matte white circular plinth in the lower-middle. A long blank white paper receipt with a gently curled end lies diagonally on the plinth. The receipt is decorated only with three simple abstract shapes: an electric-blue circle, a navy horizontal rounded bar, and an outlined navy circle. A few small electric-blue and white geometric discs and rounded bars float nearby. All objects occupy only the area between 50% and 82% of the image height, with wide margins on left and right. The top 48% is completely empty clean dark navy negative space. Soft diffused studio lighting, subtle electric-blue rim light, tactile paper texture, crisp sculptural forms. No text, no letters, no numbers, no barcodes, no QR codes, no logos, no stamps, no cards.

Video prompt (10 seconds):

> The white paper receipt with simple geometric circles and bars floats gently above the white plinth. During the first six seconds, the paper and small geometric shapes drift subtly. Then the camera slowly pulls back as the paper settles onto the plinth and the surrounding shapes come to rest, leaving a calm minimal dark navy and white studio scene. Preserve the empty upper background. No text, no numbers, no logos, no new objects.

### Plate 4D — retry 1 (used)

> Locked-off static camera, no zoom. The white paper receipt remains lying horizontally on top of the white circular plinth throughout the entire clip, only its curled edge fluttering very slightly. The small geometric shapes drift a few millimeters and then settle. All objects stay in the lower half of the frame at all times. The upper half remains completely empty dark navy background. Calm minimal studio lighting. No text, no numbers, no logos, no new objects.
