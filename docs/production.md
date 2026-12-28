# Producing a reel

Shared workflow for all four concepts. `AGENTS.md` has the content rules; this page covers the tools.

## What the footage is

No AI video-generation model was available on 2026-12-28: no video tool, no provider key and no GPU.
Shots are made in one of these ways. Say which in `output/metadata-v01.md`, and never call the result
AI-generated video or live footage.

| Method | Use for | Limits seen in tests |
| --- | --- | --- |
| Generated still + `tools/shot.py` | Most live-action shots | Real camera move with parallax. Large moves stretch edges: keep zoom under about 1.2. |
| Two or more edited stills as keyframes | One small action: a head turn, a hand, a drawer | Faces hold up well. Big steps smear, so keep each step small and add a keyframe between. No walking, no speech. |
| Blender 4.5, Cycles on CPU | Concept 03, and objects in concept 04 | 720x1280 at 6 samples with denoising took 17 s a frame, 12 samples 28 s. EEVEE was slower (no GPU). |

Sample: `concepts/01-sales-vs-profit/tests/hook-test-v01.mp4`. It is a technique test, not a deliverable:
the receipts carry faint scribbles and the shop is darker and older than the brief asks for.

## Making plates

- Ask for 9:16 (you get 720x1280), one shot per image. State "no text, letters, numbers, logos or labels".
- Keep a person and shop consistent by passing an approved plate as the reference image for every later shot.
- For a keyframe, pass the previous plate and ask for exactly one change, with everything else identical.
  `shot.py` then aligns the plates and freezes whatever did not change.
- Zoom in on hands, eyes, packaging and paper before using a plate. Reject invented lettering.

## Tools

Run `tools/setup.sh` once per machine (`--blender` for 3D). Each tool explains itself with `--help`.

| Tool | Does |
| --- | --- |
| `tools/shot.py` | Plates to a moving 1080x1920 shot. About 1 to 2 minutes per second of footage, plus 2 minutes the first time a plate is upscaled. |
| `tools/titles.py` | `cues.json` to SRT and burned-in Persian titles. |
| `tools/sound.py` | `sound.json` to original ambience and effects. No music or voices. |
| `tools/finish.sh` | Cut + titles + sound to `video-v01.mp4`, `subtitles-v01.srt` and `cover-v01.png`, then checks them. |
| `tools/check.py` | Checks format and SRT. `--sheets DIR` writes contact sheets for the full review. |

There is no narration: brief lines marked "Narration" appear as subtitles. Do not say a voiceover exists.

## Persian text

Vazirmatn 33.003, SIL Open Font License (`assets/fonts/vazirmatn/OFL.txt`). Copy the brief's text exactly,
including half-spaces, in normal typing order; libass joins and orders the letters. Never reshape text or add
letter spacing. Keep text out of the top 220 px, bottom 420 px and right 120 px, which Instagram covers.

## Files for each concept

Leave `brief.md`, `prompt.md` and `caption.md` as they are.

```
concepts/0N-name/
  edit/storyboard.md   shot list with timing, plate prompts, and rejected or failed generations
  edit/cues.json       exact on-screen Persian
  edit/sound.json
  edit/build.sh        rebuilds the video from the plates
  edit/plates/         plates used in the final cut (JPG)
  output/              video-v01.mp4, cover-v01.png, subtitles-v01.srt, metadata-v01.md
```

Scratch renders go in `work/`, which Git ignores. MP4 files go to Git LFS automatically.

## Working in parallel

- Branch from `cursor/reels-groundwork-ac8f`, one branch per concept.
- Change only your own `concepts/0N-name/` directory. Put concept-specific scripts in its `edit/`.
- Do not edit `tools/`, `assets/`, `docs/`, the root files or another concept. Report shared bugs instead.
- Commit as you go: storyboard and cues, then plates, then the reviewed export.
