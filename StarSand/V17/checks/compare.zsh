#!/bin/zsh
set -eu
cd "${0:A:h:h}"
old='../../output/一粒沙的宇宙史-前110秒-v16.mp4'
new='../../output/一粒沙的宇宙史-前110秒-v17.mp4'
# Side-by-side decoded frames from the two released masters, without enhancement.
i=0
for t in 39.66 81.68 91.73 99.23 104.85 107.45
do
ffmpeg -v error -y -ss "$t" -i "$old" -ss "$t" -i "$new" -filter_complex '[0:v]scale=1280:720:flags=lanczos,pad=1288:726[before];[1:v]scale=1280:720:flags=lanczos,pad=1280:726[after];[before][after]hstack' -frames:v 1 -q:v 1 checks/cmp_$i.jpg
i=$((i+1))
done
ffmpeg -v error -n -start_number 0 -i 'checks/cmp_%d.jpg' -vf 'tile=1x6' -frames:v 1 -q:v 1 '../../output/一粒沙的宇宙史-同机位细节对照-左16右17.jpg'
