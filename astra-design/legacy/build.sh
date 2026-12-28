#!/usr/bin/env bash
# Re-edit legacy frames in a scratch directory. All published exports are read-only inputs.
set -euo pipefail
cd "$(dirname "$0")"
i=${1:-1}
[[ "$i" =~ ^[1-4]$ ]] || exit 2
mkdir -p tmp
g++ -std=c++17 -Ofast -march=native scene.cpp -o tmp/scene
g++ -std=c++17 -Ofast -march=native edit.cpp -o tmp/edit
python plan.py
if [[ "$i" != 3 ]]; then bash plates.sh; fi
d=(../../concepts/0"$i"-*/output)
if [[ "$i" = 3 ]]; then tmp/scene 3 400 401; fi | tmp/edit "$i" cover | convert -depth 8 -size 1080x1920 rgb:- -quality 96 "tmp/$i/cover.png"
if [[ "${2:-}" = cover ]]; then exit 0; fi
case "$i" in
 3) tmp/scene 3 0 480;;
 4) tmp/scene 4 72 480;;
 *) :;;
esac | tmp/edit "$i" | ffmpeg -loglevel error -y -f rawvideo -pix_fmt rgb24 -s 1080x1920 -r 24 -i - -i "$d/video-v02.mp4" -map 0:v -map 1:a -vf 'scale=out_color_matrix=bt709:flags=accurate_rnd+full_chroma_int,format=yuv420p' -threads 4 -c:v libx264 -preset fast -crf 18 -maxrate 2900k -bufsize 4500k -colorspace bt709 -color_trc bt709 -color_primaries bt709 -c:a copy -movflags +faststart "tmp/$i/review.mp4"
