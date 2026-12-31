#!/bin/zsh
set -euo pipefail
cd "${0:A:h}"
source ../.venv/bin/activate
mkdir -p render checks reviews
# Preserve any earlier plate in V14 when rebuilding.
[[ ! -L render/Light.mp4 ]] || unlink render/Light.mp4
python camera.py -W 1920 --first 0 --last 330 --aa 22 -o render/Light.mp4
python camera.py -W 1920 --first 330 --last 780 --aa 4 -o render/Orbit.mp4
python camera.py -W 1920 --first 780 --last 1140 --aa 4 -o render/Approach.mp4
python camera.py -W 1920 --first 1140 --last 1380 --aa 4 -o render/Thaw.mp4
python camera.py -W 1920 --first 1380 --last 1830 --aa 4 -o render/Glide.mp4
python camera.py -W 1920 --first 1830 --last 2220 --aa 4 -o render/Firing.mp4
ffmpeg -v error -y -f concat -safe 0 -i render/join.txt -map 0:v:0 -c copy -movflags +faststart render/Crossing74.mp4 && ffprobe -v error -show_entries stream=duration,nb_frames,width,height -of compact render/Crossing74.mp4
python mix.py
python checks/flow.py render/Crossing74.mp4 v15 >reviews/motion.txt
python checks/scale.py >reviews/trajectory.csv
