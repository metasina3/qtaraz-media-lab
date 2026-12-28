#!/usr/bin/env bash
# Final export: grade, burn in the titles, add sound, write MP4 + SRT + cover.
#   tools/finish.sh --picture cut.mp4 --cues cues.json --out-dir concepts/01-x/output \
#       [--sound sound.wav] [--grade "eq=gamma=1.1"] [--cover-at 1.2] [--version v01]
# Shots should be cut together first: ffmpeg -f concat -safe 0 -i list.txt -c copy cut.mp4
set -euo pipefail
root="$(cd "$(dirname "$0")/.." && pwd)"

picture= cues= out= sound= grade=null cover=1.0 version=v01
while [ $# -gt 0 ]; do
  case "$1" in
    --picture) picture=$2 ;; --cues) cues=$2 ;; --out-dir) out=$2 ;; --sound) sound=$2 ;;
    --grade) grade=$2 ;; --cover-at) cover=$2 ;; --version) version=$2 ;;
    *) sed -n '2,5s/^# //p' "$0" >&2; exit 2 ;;
  esac
  shift 2
done
[ -n "$picture" ] && [ -n "$cues" ] && [ -n "$out" ] || { sed -n '2,5s/^# //p' "$0" >&2; exit 2; }

work="$(mktemp -d)"
trap 'rm -rf "$work"' EXIT
mkdir -p "$out"
python3 "$root/tools/titles.py" "$cues" --srt "$out/subtitles-$version.srt" --ass "$work/titles.ass"
length="$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$picture")"

if [ -n "$sound" ]; then audio=(-i "$sound"); else audio=(-f lavfi -i "anullsrc=r=48000:cl=stereo"); fi
ffmpeg -y -loglevel error -i "$picture" "${audio[@]}" -t "$length" \
  -vf "scale=1080:1920:flags=lanczos,setsar=1,$grade,subtitles=$work/titles.ass:fontsdir=$root/assets/fonts/vazirmatn,format=yuv420p" \
  -map 0:v -map 1:a -c:v libx264 -preset slow -crf 17 -maxrate 16M -bufsize 32M -profile:v high -level 4.2 \
  -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv \
  -c:a aac -b:a 192k -ar 48000 -movflags +faststart "$out/video-$version.mp4"
ffmpeg -y -loglevel error -ss "$cover" -i "$out/video-$version.mp4" -frames:v 1 "$out/cover-$version.png"
python3 "$root/tools/check.py" "$out" --version "$version"
