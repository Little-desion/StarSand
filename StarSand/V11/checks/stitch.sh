#!/bin/zsh
set -e
ffmpeg -v error -f concat -safe 0 -i render/fix.txt -map 0:v:0 -c copy -movflags +faststart -y render/01-Star.mp4
ffprobe -v error -show_entries stream=nb_frames,start_time,duration -of compact render/01-Star.mp4
cp checks/{light.txt,detail.jpg,slow.log} checks/passC/
zsh checks/build.sh >reviews/build.log
cat reviews/build.log
./checks/slow render/Crossing74.mp4 > checks/slow.log
grep Ended checks/slow.log

