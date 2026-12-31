#!/bin/zsh
set -eu
cd "${0:A:h:h}"
i=0
for t in 38.04 39.16 39.97 40.66
do
 ffmpeg -v error -y -ss "$t" -i '../../output/一粒沙的宇宙史-前110秒-v19.mp4' -ss "$t" -i '../../output/一粒沙的宇宙史-前110秒-v20.mp4' -filter_complex '[0:v]scale=1024:576:flags=lanczos,pad=1032:582[before];[1:v]scale=1024:576:flags=lanczos,pad=1024:582[after];[before][after]hstack' -frames:v 1 "checks/corners$i.png"
 i=$((i+1))
done
ffmpeg -v error -n -start_number 0 -i 'checks/corners%d.png' -vf 'tile=1x4' -frames:v 1 -q:v 1 '../../output/一粒沙的宇宙史-风雪奔流-左19右20.jpg'
ffmpeg -v error -y -i '../../output/一粒沙的宇宙史-风雪奔流-左19右20.jpg' -vf scale=950:-2 -frames:v 1 -q:v 2 checks/split.jpg
