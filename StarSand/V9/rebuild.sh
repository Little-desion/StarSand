#!/bin/zsh
set -eu
cd "${0:A:h}"
source ../.venv/bin/activate
mkdir -p assets checks render/movement
test -s ../V8/render/Crest48.mp4
test -s ../V7/assets/strand.npy
for file in lroc_color_16bit_srgb_4k.tif ldem_16.tif; do
  if [[ ! -s "assets/$file" ]]; then
    curl -fsSL --retry 2 "https://assets.science.nasa.gov/content/dam/science/cds/svs/a000000/a004700/a004720/$file" -o "assets/$file"
  fi
done
python cine.py -W 1920 --first 1440 --last 1627 --aa 4 -o render/06-Glass.mp4
python cine.py -W 1920 --first 1627 --last 1884 --aa 3 -o render/07-Moon.mp4
python cine.py -W 1920 --first 1884 --last 2220 --aa 4 -o render/08-Crucible.mp4
python music.py
python mix.py
swiftc checks/playback.swift -o checks/playback
zsh join.sh
