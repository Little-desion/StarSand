#!/bin/zsh
set -euo pipefail
cd "${0:A:h}"
source ../.venv/bin/activate
name=$1
first=$2
last=$3
aa=$4
date
python finale.py --first $((first*30)) --last $((last*30)) -W 1920 --aa "$aa" -o "render/$name.mp4" > "checks/$name.log" 2>&1
tail -4 "checks/$name.log"
ffprobe -v error -show_entries stream=width,height,nb_frames,duration -of csv "render/$name.mp4"
stat -f '%z bytes' "render/$name.mp4"
date

