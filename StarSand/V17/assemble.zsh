#!/bin/zsh
set -eu
cd "${0:A:h}"
source ../.venv/bin/activate
ffmpeg -v error -y -f concat -safe 0 -i render/join.txt -map 0:v -c copy -movflags +faststart render/Filament110.mp4
python checks/timestamps.py render/Filament110.mp4 | tee reviews/clock.txt
python continuity.py > reviews/next.csv
cmp reviews/next.csv ../V16/reviews/next.csv && echo "Lens motion matches at the exit"
python checks/joins.py > reviews/joins.txt
python checks/flow.py render/Filament110.mp4 v17 > reviews/motion.txt
head -4 reviews/motion.txt
