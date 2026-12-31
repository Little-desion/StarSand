#!/bin/zsh
set -e
ffmpeg -v error -f concat -safe 0 -i render/join.txt -map 0:v:0 -c copy -movflags +faststart -y render/Crossing74.mp4
ffprobe -v error -show_entries stream=codec_name,nb_frames,duration,width,height,pix_fmt,r_frame_rate -show_entries format=size -of json render/Crossing74.mp4 > reviews/source.json
cat reviews/source.json
python checks/tempo.py render/Crossing74.mp4 > checks/light.txt
python checks/follow.py render/Crossing74.mp4 
python checks/match.py render/Crossing74.mp4 > checks/match-cut.log
tail -3 checks/match-cut.log

