#!/bin/zsh
set -euo pipefail
cd "${0:A:h}"
source ../.venv/bin/activate
mkdir -p render checks reviews
for reel in Light Orbit Approach Glide Firing
do
  [[ -f render/$reel.mp4 ]] || ln -s "../../V15/render/$reel.mp4" "render/$reel.mp4"
done
python camera.py --first 1140 --last 1380 --aa 4 -W 1920 -o render/Thaw.mp4
python advance.py --first 2220 --last 2820 --aa 5 -W 1920 -o render/Pull.mp4
python advance.py --first 2820 --last 3300 --aa 6 -W 1920 -o render/HalfSecond.mp4
python farshore.py
ffmpeg -v error -y -f concat -safe 0 -i render/join.txt -map 0:v -c copy -movflags +faststart render/Filament110.mp4
python checks/timestamps.py render/Filament110.mp4
python checks/joins.py >reviews/joins.txt
python checks/flow.py render/Filament110.mp4 v16 >reviews/motion.txt
python continuity.py >reviews/next.csv
