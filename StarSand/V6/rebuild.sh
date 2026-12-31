#!/bin/zsh
set -eu
source ../.venv/bin/activate
python cine.py -W 1920 --aa 5 --first 0 --last 154 -o render/Strike.mp4
python cine.py -W 1920 --aa 5 --first 154 --last 423 -o render/Surf.mp4
ffmpeg -v error -ss 2 -i ../V5/render/Drop.mp4 -map 0:v -c copy -movflags +faststart -y render/Dew.mp4
ffmpeg -v error -y -i render/Strike.mp4 -frames:v 1 -c:v png -compression_level 4 render/Approach.png
python mix.py
swiftc checks/playback.swift -o checks/playback
zsh join.sh


