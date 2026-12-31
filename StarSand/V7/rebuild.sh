#!/bin/zsh
set -eu
source ../.venv/bin/activate
ffmpeg -v error -y -i ../V6/render/Strike.mp4 -frames:v 89 -map 0:v -c copy -movflags +faststart render/Star.mp4
python cine.py -W 1920 --aa 7 --first 89 --last 154 -o render/Ejecta.mp4
python cine.py -W 1920 --aa 6 --first 154 --last 238 -o render/Rain.mp4
ffmpeg -v error -y -ss 7.933333 -i ../V6/render/Flight18.mp4 -map 0:v -c copy -movflags +faststart render/Tide.mp4
python mix.py
swiftc checks/playback.swift -o checks/playback
zsh join.sh
