#!/bin/zsh
set -eu
set -o pipefail
cd "${0:A:h:h}"
source ../.venv/bin/activate
mp4='../../output/一粒沙的宇宙史-前142秒-v22.mp4'
clip='../../output/一粒沙的宇宙史-逃出那颗星-第103至142秒-v22.mp4'
ffmpeg -nostdin -v error -n -ss 103 -i "$mp4" -t 39 -map 0:v:0 -map 0:a:0 -c:v libx264 -preset veryfast -crf 13 -pix_fmt yuv420p -c:a aac -b:a 256k -movflags +faststart "$clip"
ffmpeg -v error -xerror -i "$clip" -f null -
python checks/clips.py "$mp4" "$clip" 103 39 > reviews/fire.txt
cat reviews/fire.txt
./checks/continuous "$clip" > checks/fire.log
grep -E 'no pixel|Ended' checks/fire.log
