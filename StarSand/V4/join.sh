#!/bin/zsh
set -eu
printf "file 'Fire.mp4'\nfile 'Foam.mp4'\nfile 'Swash.mp4'\nfile 'Undertow.mp4'\n" > render/take.txt
ffmpeg -loglevel error -y -f concat -safe 0 -i render/take.txt -c copy -movflags +faststart render/Shore18.mp4
ffprobe -v error -show_entries stream=width,height,nb_frames,r_frame_rate,duration,start_time -of compact render/Shore18.mp4
ffmpeg -v error -y -i render/Shore18.mp4 -i render/Soundtrack.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -movflags +faststart checks/picture.mp4
./checks/playback "$PWD/checks/picture.mp4" > checks/secondlook.log &
player=$!
python review.py checks/picture.mp4 refined > checks/secondlook.txt
python motion_check.py ../V3/render/Stardust30.mp4 render/Shore18.mp4 > checks/comparison.txt
wait $player
cat checks/secondlook.txt checks/comparison.txt
tail -8 checks/secondlook.log
