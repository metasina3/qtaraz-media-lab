# QTaraz reels 01–04 — Persian-narrated v02

Staged v02 outputs for managerial review. Not published to Instagram.

Each `<concept>/output/` directory contains `video-v02.mp4`, `voiceover-v02.wav`, `metadata-v02.md`, and an updated `README.md`.
To integrate these files, copy each directory's contents into the corresponding `concepts/<concept>/output/` directory, replacing only that directory's `README.md`. Do not replace any `v01` file.
The updated README links assume this final location, where v01 and v02 files sit side by side. Both versions use the original `subtitles-v01.srt` and `cover-v01.png`.

## Editable files

- `editable/produce_v02.py`: generates Persian narration and mixes it with the original ambience and sound effects.
- `editable/verify_v02.py`: verifies the exported files and writes `editable/qa-v02.json`.
- `editable/narration-prompts-v02.json`: exact text, voice, and rate sent to the TTS service for each cue.
- `editable/tts/`: saved original TTS clips used in the final renders.
- `editable/<concept>-production.json`: cue alignment, processing details, and source checksums.

## Reproduce

Requires FFmpeg and ffprobe. From the repository root:

~~~bash
python -m pip install -r batch2/reels-01-04-v02/editable/requirements.txt
python batch2/reels-01-04-v02/editable/produce_v02.py --offline
python batch2/reels-01-04-v02/editable/verify_v02.py
~~~

Omit `--offline` to allow new TTS requests if a cached clip is missing. Use `--concept 01-sales-vs-profit` to render one concept.
The default source root is the repository root three levels above the script. Pass `--source-root /path/to/repo` if the original `concepts/` directory is elsewhere.
The production script writes only to this staging directory. If audio is regenerated, update the metadata and README measurements afterward.
