# Concept 03 outputs — یک فروشگاه در یک قاب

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
| [video-v02.mp4](video-v02.mp4) | v02 video with Persian narration, 20 seconds, 1080×1920, 30 fps, H.264/AAC. |
| [voiceover-v02.wav](voiceover-v02.wav) | Standalone v02 Persian voiceover, mono 48 kHz 16-bit PCM. |
| [metadata-v02.md](metadata-v02.md) | v02 narration, voice, cue timing, loudness, and limitations. |

Store MP4 files with Git LFS according to the repository rules. The v02 narration script is `batch2/reels-01-04-v02/editable/produce_v02.py`.

## v01 — original production notes

Prototype for managerial review. This is a conceptual visualization («نمایش مفهومی») and has not been published to Instagram.

| File | Description | Size |
| --- | --- | ---: |
| [video-v01.mp4](video-v01.mp4) | Final vertical video, 1080×1920, 30 fps, 20 seconds, H.264/AAC. | 3,281,950 bytes |
| [cover-v01.png](cover-v01.png) | Cover image, 1080×1920 PNG, with Persian title and conceptual label. | 768,956 bytes |
| [subtitles-v01.srt](subtitles-v01.srt) | Persian subtitles, UTF-8 SRT. | 364 bytes |
| [metadata-v01.md](metadata-v01.md) | Original prompt, script, storyboard, caption, generation prompts, technical specifications, and limitations. | 15,387 bytes |

### Storage

`video-v01.mp4` is stored with **Git LFS**, following the repository's `.gitattributes` rule `*.mp4 filter=lfs diff=lfs merge=lfs -text`. Install Git LFS and run `git lfs pull` to retrieve the video after cloning. The export itself is under 14 MB.

Stable repository path: `concepts/03-mobile-retail-concept/output/video-v01.mp4`.
