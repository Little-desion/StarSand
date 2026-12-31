#!/bin/zsh
set -eu
cat > render/join.txt <<'LIST'
file '../../V7/render/Surge18.mp4'
duration 18.000000
file '02-Wind.mp4'
duration 4.500000
file '03-Ember.mp4'
duration 5.866667
file '04-Crest.mp4'
duration 10.033333
file '05-Sea.mp4'
LIST
ffmpeg -v error -y -f concat -safe 0 -i render/join.txt -c copy -movflags +faststart render/Crest48.mp4
ffprobe -v error -show_entries stream=width,height,nb_frames,r_frame_rate,duration,start_time -of compact render/Crest48.mp4
ffmpeg -v error -y -i render/Crest48.mp4 -i render/Soundtrack.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -movflags +faststart checks/continuity.mp4
./checks/playback "$PWD/checks/continuity.mp4" > checks/rough.log &
player=$!
python review.py checks/continuity.mp4 first-diff >checks/rough-metrics.txt
wait $player
python checks/contact.py 6 227 rough
tail -7 checks/rough.log
cat checks/rough-metrics.txt
