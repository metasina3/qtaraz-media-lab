# Metadata: «یک فروشگاه در یک قاب», v01

Draft prototype. Not published anywhere. A conceptual visual, not a product demo.

| | |
| --- | --- |
| Made | 28–29 December 2026 (UTC) |
| Method | 3D scene modelled and animated in code: Blender 4.5.18 LTS, Cycles on a 4-core CPU. Not AI-generated video, not live footage. No image or video model was used. |
| Written and run by | Cursor cloud agent |
| Video | `video-v01.mp4`: 1080x1920, 24 fps, 480 frames, 20.00 s, H.264 yuv420p, AAC, 16.5 MB (Git LFS) |
| Picture | Rendered at 900x1600, 8 samples a pixel, denoised, then enlarged to 1080x1920 with light sharpening |
| Sound | Original, synthesised by `edit/sound.py`: room tone, panels, small material taps. No music, no voice. -19.9 LUFS integrated, -1.8 dBFS true peak |
| Text | Vazirmatn from `assets/fonts`, added in editing. The shop sign «خواربار» and house number «۱۲» are 3D shapes from the same font |
| Cover | `cover-v01.png`, the frame at 0.42 s, with its title |
| Subtitles | `subtitles-v01.srt`, 3 cues. «نمایش مفهومی» is burned into the picture only, 16.2–19.9 s |

Original prompt: `../prompt.md`. Script: `../brief.md`. Caption: `../caption.md`. Storyboard: `../edit/storyboard.md`.
The 10–16 s line is written as narration in the brief. It is shown as on-screen text because there is no voiceover.

To rebuild: `tools/setup.sh --blender`, `pip install uharfbuzz fonttools`, then `edit/render.sh` and `edit/build.sh`.
The first full render took about 7 hours and the partial re-render about 2.

## Reviewed

- All 480 frames of the export on contact sheets, plus full-size checks of the fold, the docking and all text.
- Persian: spelling, joining, half-spaces and line breaks of every line in the picture and the SRT.
- Text margins, measured: at least 127 px at the sides and 245 px at the top.
- Flicker: brightness and frame differences over the whole film. The only spikes are the three cuts and two
  panels slamming shut (frames 41 and 64). No black or frozen stretches.
- Collisions: exact mesh tests on every frame from 100 to 400, and every second frame of the fold.
- `tools/check.py` passes.

## What went wrong on the way

- First animatic: goods hung where the walls fold and the frame rises. They now wait beside the shop until it has closed.
- First full render (frames 223–358): goods passed through each other while docking, for example a carton through the
  rice sack. The collision test had listed most of these before that render, and they should have been fixed then.
  Each item now takes a small detour, the back receipts land first, and those 136 frames were rendered again.
- One of those detours pushed the pomegranate crate up to 41 px out of the picture. It was replaced before rendering.

## Limitations

- Brief contacts remain, one to three fast, motion-blurred frames each: about ten as goods burst out and the
  shelves leave the shop (frames 20–56), and two while docking (frames 244 and 303).
- The sound was checked by measurement only. Nobody has listened to it yet.
- The review used frames and measurements, not playback on a phone.
- The picture is enlarged from 900x1600, and with 8 samples a pixel very fine detail is softer than a full-size render.
- The look is a stylised miniature, not photoreal, although the prompt asks for photoreal materials.
- The fold is a designed illusion: small stock shrinks away as it flies, and goods grow as they dock.
- «نمایش مفهومی» appears only in the last 4 seconds, as the brief asks. The cover does not carry it.
