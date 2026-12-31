#!/bin/zsh
set -eu
cat > render/join.txt <<'LIST'
file '../../V8/render/Crest48.mp4'
duration 48.000000
file '06-Glass.mp4'
duration 6.233333
file '07-Moon.mp4'
duration 8.566667
file '08-Crucible.mp4'
LIST
ffmpeg -v error -y -f concat -safe 0 -i render/join.txt -c copy -movflags +faststart render/Lens74.mp4
ffprobe -v error -show_entries stream=width,height,nb_frames,r_frame_rate,duration,start_time -of compact render/Lens74.mp4
ffmpeg -v error -y -i render/Lens74.mp4 -i render/Soundtrack.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -movflags +faststart checks/continuity.mp4
./checks/playback "$PWD/checks/continuity.mp4" > checks/rough.log &
player=$!
python review.py checks/continuity.mp4 first-diff >checks/rough-metrics.txt
wait $player
python checks/contact.py 6 227 rough
tail -7 checks/rough.log
cat checks/rough-metrics.txt

