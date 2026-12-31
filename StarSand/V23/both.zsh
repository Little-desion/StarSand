#!/bin/zsh
set -euo pipefail
cd "${0:A:h}"
source ../.venv/bin/activate
date
python camera.py -W 1920 --first 150 --last 418 --aa 19 -o render/Salt268.mp4 > checks/Salt268.log 2>&1
tail -4 checks/Salt268.log
date
python camera.py -W 1920 --first 1140 --last 1590 --aa 5 -o render/Breeze450.mp4 > checks/Breeze450.log 2>&1
tail -4 checks/Breeze450.log
date
./picture.zsh

