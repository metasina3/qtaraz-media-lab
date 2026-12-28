#!/bin/bash
set -eo pipefail
cd "$(dirname "$0")"
node export.js
printf '%s\n' ../concepts/0[56]*/output/slide*svg | xargs -P4 -n1 inkscape --export-type=png
for i in ../concepts/0[56]*/output;do cp "$i/slide-01-v01.png" "$i/cover-v01.png";done
