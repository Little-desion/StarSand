#!/bin/zsh
set -eu
cd "${0:A:h:h}"
source ../.venv/bin/activate
old='../../output/一粒沙的宇宙史-前110秒-v19.mp4'
new='../../output/一粒沙的宇宙史-前110秒-v20.mp4'
pair='../../output/一粒沙的宇宙史-风雪奔流-上19下20.mp4'
ffmpeg -nostdin -v error -n -ss 35.6 -i "$old" -ss 35.6 -i "$new" -filter_complex '[0:v]scale=1280:720:flags=lanczos,setsar=1,pad=1280:728:0:0:color=0x101015[top];[1:v]scale=1280:720:flags=lanczos,setsar=1[low];[top][low]vstack=inputs=2[together]' -map '[together]' -map 1:a:0 -t 8 -c:v libx264 -preset veryfast -crf 14 -pix_fmt yuv420p -c:a aac -b:a 256k -movflags +faststart "$pair"
ffmpeg -v error -xerror -i "$pair" -f null -
python checks/pair.py "$old" "$new" "$pair" >reviews/pair.txt
cat reviews/pair.txt

