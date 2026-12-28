#!/bin/bash
set -eo pipefail
cd "$(dirname "$0")"
id=$1
d=$(echo ../concepts/0"$id"-*/output)
v="${2:-/tmp/qtaraz-$id-silent.mp4}"
node frames.js "$id" cover
inkscape "$d/cover-v01.svg" --export-type=png
node frames.js "$id" render | python raster.py | ffmpeg -y -loglevel error -filter_threads 2 -f rawvideo -pix_fmt bgra -r 24 -s 1080x1920 -i - -vf "scale=out_color_matrix=bt709:flags=accurate_rnd+full_chroma_int,format=yuv420p" -c:v libx264 -preset fast -crf 16 -colorspace bt709 -color_trc bt709 -color_primaries bt709 -threads 4 -movflags +faststart "$v"
