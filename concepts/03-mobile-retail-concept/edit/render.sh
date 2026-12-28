#!/usr/bin/env bash
# Renders the picture. Finished frames are kept, so stop and start it as often as you like.
#   edit/render.sh [1-480]     (run it in tmux; about 40 to 55 s a frame on a 4-core CPU)
set -euo pipefail
cd "$(dirname "$0")/.."
blender="${QTARAZ_CACHE:-$HOME/.cache/qtaraz-reels}/blender-4.5.18-linux-x64/blender"
[ -f edit/textures/lettering.json ] || python3 edit/make_textures.py
"$blender" -b -P edit/scene.py -- --out work/frames --frames "${1:-1-480}" | grep -E "^(frame|built|Error|Traceback)"
