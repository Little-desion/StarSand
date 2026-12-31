#!/bin/zsh
set -eu
cd "${0:A:h}"
source ../.venv/bin/activate
mkdir -p render checks reviews
python camera.py -W 1920 --first 330 --last 840 --aa 4 -o render/Sunrise.mp4
python camera.py -W 1920 --first 840 --last 1436 --aa 4 -o render/Summit.mp4
python camera.py -W 1920 --first 1436 --last 1620 --aa 5 -o render/Tide.mp4
python camera.py -W 1920 --first 1620 --last 1920 --aa 4 -o render/Meridian.mp4
python camera.py -W 1920 --first 1920 --last 2220 --aa 5 -o render/Silica.mp4
ffmpeg -v error -y -f concat -safe 0 -i render/join.txt -map 0:v:0 -c copy -movflags +faststart render/Crossing74.mp4
python mix.py
