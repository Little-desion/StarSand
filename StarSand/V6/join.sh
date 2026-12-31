#!/bin/zsh
set -eu
printf "file 'Strike.mp4'\nduration 5.133333\nfile 'Surf.mp4'\nduration 8.966667\nfile 'Dew.mp4'\n" >render/join.txt
ffmpeg -v error -y -f concat -safe 0 -i render/join.txt -c copy -movflags +faststart render/Flight18.mp4
ffprobe -v error -show_entries stream=width,height,nb_frames,r_frame_rate,duration,start_time -of compact render/Flight18.mp4
ffmpeg -v error -y -i render/Flight18.mp4 -i render/Soundtrack.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -movflags +faststart checks/silenttext.mp4
./checks/playback "$PWD/checks/silenttext.mp4" > checks/first.log &
player=$!
python review.py checks/silenttext.mp4 first-diff > checks/first.txt
python motion_check.py ../V5/render/Flight18.mp4 render/Flight18.mp4 > checks/comparison.txt
wait $player
tail -8 checks/first.log
cat checks/first.txt checks/comparison.txt
python checks/contact.py 4 242 first



