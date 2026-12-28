#!/usr/bin/env bash
# Picture, titles and sound to output/video-v01.mp4, SRT and cover. Run edit/render.sh first.
#   edit/build.sh [output directory]
set -euo pipefail
cd "$(dirname "$0")/.."
out="${1:-output}"
count=$(find work/frames -name '0*.png' | wc -l)
[ "$count" -eq 480 ] || { echo "Only $count of 480 frames are rendered; run edit/render.sh" >&2; exit 1; }
ffmpeg -y -loglevel error -framerate 24 -i work/frames/%04d.png \
  -vf "scale=1080:1920:flags=lanczos:out_color_matrix=bt709:out_range=tv,unsharp=5:5:0.35:3:3:0,format=yuv444p" \
  -c:v libx264 -preset medium -crf 8 -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv work/picture.mp4
python3 edit/sound.py --out work/sound.wav
../../tools/finish.sh --picture work/picture.mp4 --cues edit/cues.json --sound work/sound.wav --out-dir "$out" --cover-at 0.42
