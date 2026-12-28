#!/bin/bash
# New graphics need a picture render. Legacy cuts read the original streams.
set -eo pipefail
cd "$(dirname "$0")"
id=$1
d=$(echo ../concepts/0"$id"-*/output)
if ((id < 5));then
 v=02
 src="$d/video-v01.mp4"
 bed=0:a
 audio=()
 gain=-11dB
else
 v=01
 src="${2:-/tmp/qtaraz-$id-silent.mp4}"
 audio=(-i "$d/effects-v01.wav")
 bed=2:a
 gain=-5dB
fi
ffmpeg -v error -y -i "$src" -i "$d/voiceover-v$v.wav" "${audio[@]}" -filter_complex "[1:a]pan=stereo|c0=c0|c1=c0,highpass=f=75,acompressor=threshold=0.16:ratio=2:attack=10:release=100:makeup=1.48[voice];[$bed]volume=$gain[fx];[voice][fx]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.79:level=0:latency=1[out]" -map 0:v -map '[out]' -c:v copy -c:a aac -b:a 192k -ar 48000 -movflags +faststart -metadata title="QTaraz | Astra 0$id v$v | FA" -metadata:s:a:0 language=fas "$d/video-v$v.mp4"
