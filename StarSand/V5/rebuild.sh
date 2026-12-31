#!/bin/zsh
set -eu
source ../.venv/bin/activate
python cine.py -W 1920 --aa 5 --first 0 --last 154 -o render/Strike.mp4
python cine.py -W 1920 --aa 5 --first 154 --last 363 -o render/Surf.mp4
ffmpeg -v error -ss 3.966667 -i ../V4/render/Undertow.mp4 -map 0:v -c copy -movflags +faststart -y render/Drop.mp4
python mix.py
swiftc checks/playback.swift -o checks/playback
zsh join.sh
