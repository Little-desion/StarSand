#!/bin/zsh
set -euo pipefail
cd "${0:A:h}"
source ../.venv/bin/activate
mkdir -p render checks reviews
python camera.py -W 1920 --first 0 --last 330 --aa 22 -o render/Light.mp4
python camera.py -W 1920 --first 330 --last 846 --aa 4 -o render/Perihelion.mp4
python camera.py -W 1920 --first 846 --last 1440 --aa 4 -o render/Ridge.mp4
python camera.py -W 1920 --first 1440 --last 1635 --aa 5 -o render/Hour.mp4
python camera.py -W 1920 --first 1635 --last 2220 --aa 4 -o render/Spectrum.mp4
ffmpeg -v error -y -f concat -safe 0 -i render/join.txt -map 0:v:0 -c copy -movflags +faststart render/Crossing74.mp4 && ffprobe -v error -show_entries stream=duration,nb_frames,width,height -of compact render/Crossing74.mp4
python mix.py
python checks/flow.py render/Crossing74.mp4 v14 >reviews/motion.txt
python checks/scale.py >reviews/trajectory.csv
