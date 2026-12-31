#!/bin/zsh
set -eu
set -o pipefail
cd "${0:A:h:h}"
source ../.venv/bin/activate
mp4='../../output/一粒沙的宇宙史-前142秒-v21.mp4'
clip='../../output/一粒沙的宇宙史-半秒-第107至142秒-v21.mp4'
ffmpeg -nostdin -v error -n -ss 107 -i "$mp4" -t 35 -map 0:v:0 -map 0:a:0 -c:v libx264 -preset veryfast -crf 13 -pix_fmt yuv420p -c:a aac -b:a 256k -movflags +faststart "$clip"
ffmpeg -v error -xerror -i "$clip" -f null -
python checks/clips.py "$mp4" "$clip" 107 35 > reviews/fire.txt
cat reviews/fire.txt
./checks/tailplay "$clip" > checks/fire.log
grep -E 'no pixel|Ended' checks/fire.log
