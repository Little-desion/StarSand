#!/bin/zsh
set -eu
set -o pipefail
cd "${0:A:h:h}"
source ../.venv/bin/activate
mp4='../../output/一粒沙的宇宙史-完整版-180秒-v23.mp4'
clip='../../output/一粒沙的宇宙史-顺坡而下-第36至53秒-v23.mp4'
ffmpeg -nostdin -v error -n -ss 36 -i "$mp4" -t 17 -map 0:v:0 -map 0:a:0 -c:v libx264 -preset veryfast -crf 15 -pix_fmt yuv420p -c:a aac -b:a 256k -movflags +faststart "$clip"
ffmpeg -v error -xerror -i "$clip" -f null -
python checks/clips.py "$mp4" "$clip" 36 17 > reviews/wind.txt
cat reviews/wind.txt
./checks/continuous "$clip" > checks/wind.log
grep -E 'no pixel|Ended' checks/wind.log
