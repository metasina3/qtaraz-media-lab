#!/usr/bin/env bash
# Prepares a fresh Linux VM for rendering. Idempotent; needs no accounts, keys or GPU.
#   tools/setup.sh             Python packages and models
#   tools/setup.sh --blender   also Blender 4.5 LTS (about 370 MB), for 3D shots
# Large downloads go to $QTARAZ_CACHE (default ~/.cache/qtaraz-reels), never into the repo.
set -euo pipefail
cd "$(dirname "$0")/.."

CACHE="${QTARAZ_CACHE:-$HOME/.cache/qtaraz-reels}"
mkdir -p "$CACHE/models/realesrgan"

fetch() { # url sha256 destination
  if [ -f "$3" ] && echo "$2  $3" | sha256sum -c --status; then return; fi
  curl -fL --retry 4 -o "$3.part" "$1"
  echo "$2  $3.part" | sha256sum -c --status || { echo "Checksum mismatch: $1" >&2; exit 1; }
  mv "$3.part" "$3"
}

for tool in ffmpeg ffprobe git-lfs python3 curl; do
  command -v "$tool" >/dev/null || { echo "Missing $tool: install it with your package manager" >&2; exit 1; }
done
grep -q ' subtitles ' <<<"$(ffmpeg -hide_banner -filters 2>/dev/null)" || { echo "ffmpeg lacks libass" >&2; exit 1; }
git lfs install --local >/dev/null

if ! python3 -c 'import numpy, cv2, onnxruntime' 2>/dev/null; then
  python3 -m pip install --quiet --user --break-system-packages -r tools/requirements.txt
fi

fetch "https://huggingface.co/onnx-community/depth-anything-v2-small/resolve/main/onnx/model.onnx" \
  "afb6a5c28f3b6bf1618c6e43f02073ef9dfdc70e937502d51603e57b0a1df10c" "$CACHE/models/depth_anything_v2_small.onnx"
fetch "https://huggingface.co/t9749/rife-4.25-lite-onnx/resolve/main/rife_v425lite.onnx" \
  "702802d0862ab78f2d72133c6bc3768e7e89b81756f7cd51d1055a2fe3d06577" "$CACHE/models/rife_v425lite.onnx"
for f in "model.onnx 2d1810f8b75c6a899487decf933697241eafbe6327d7b723674ba6df73a08fda" \
         "model.data 512d0ec9940c2e9d85d27f2952f12a0b77b7841dc22df4ce9f3ea458bc98f37f"; do
  fetch "https://huggingface.co/TheGuy444/Real-ESRGAN-ONNX/resolve/main/onnx/${f% *}" "${f#* }" "$CACHE/models/realesrgan/${f% *}"
done

if [ "${1:-}" = "--blender" ]; then
  dir="$CACHE/blender-4.5.18-linux-x64"
  if [ ! -x "$dir/blender" ]; then
    fetch "https://ftp.halifax.rwth-aachen.de/blender/release/Blender4.5/blender-4.5.18-linux-x64.tar.xz" \
      "1109ac2261edee8d1074283ddefc6f150a7590e1d6c73ac00144ce64cc81ffad" "$CACHE/blender.tar.xz"
    tar xf "$CACHE/blender.tar.xz" -C "$CACHE"
    rm "$CACHE/blender.tar.xz"
  fi
  echo "Blender: $dir/blender"
fi
echo "Ready. Models: $CACHE/models"
