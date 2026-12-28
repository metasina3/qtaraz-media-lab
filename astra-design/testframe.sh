#!/bin/bash
set -eo pipefail
cd "$(dirname "$0")"
node frames.js "$1" "$2" | python raster.py | ffmpeg -threads 1 -filter_threads 1 -v error -y -f rawvideo -pixel_format bgra -s 1080x1920 -i - -vf scale=320:568 -frames:v 1 "$3"
