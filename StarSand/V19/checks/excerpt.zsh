#!/bin/zsh
set -eu
cd "${0:A:h:h}"
source ../.venv/bin/activate
mp4='../../output/一粒沙的宇宙史-前110秒-v19.mp4'
clip='../../output/一粒沙的宇宙史-冰棱掠光-第33至45秒-v19.mp4'
ffmpeg -nostdin -v error -n -ss 33 -i "$mp4" -t 12 -map 0:v:0 -map 0:a:0 -c:v libx264 -preset veryfast -crf 13 -pix_fmt yuv420p -c:a aac -b:a 256k -movflags +faststart "$clip"
ffmpeg -v error -xerror -i "$clip" -f null -
python checks/clips.py "$mp4" "$clip" > reviews/clips.txt
cat reviews/clips.txt
./checks/slow "$clip" > checks/wind.log
grep -E 'no pixel|Ended' checks/wind.log
