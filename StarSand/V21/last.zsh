#!/bin/zsh
set -euo pipefail
cd "${0:A:h}"
source ../.venv/bin/activate
ffmpeg -v error -y -f concat -safe 0 -i render/end.txt -map 0:v -c copy -movflags +faststart render/Collapse32.mp4
stat -f '%z bytes' render/Collapse32.mp4
ffmpeg -v error -y -f concat -safe 0 -i render/both.txt -map 0:v -c copy -movflags +faststart render/Journey142.mp4
python checks/length.py render/Journey142.mp4 | tee reviews/clock.txt

