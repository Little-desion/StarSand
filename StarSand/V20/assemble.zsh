#!/bin/zsh
set -eu
set -o pipefail
cd "${0:A:h}"
source ../.venv/bin/activate
ffmpeg -v error -y -f concat -safe 0 -i render/join.txt -map 0:v -c copy -movflags +faststart render/Filament110.mp4
python checks/timestamps.py render/Filament110.mp4 | tee reviews/clock.txt
python checks/plates.py | tee reviews/matched.txt
python checks/luma.py render/Crosswind.mp4 0 > reviews/tonality.txt
tail -5 reviews/tonality.txt
python checks/joins.py > reviews/joins.txt
python checks/flow.py render/Filament110.mp4 v20 > reviews/motion.txt
head -4 reviews/motion.txt
stat -f "%z bytes" render/Filament110.mp4
