#!/bin/zsh
set -eu
set -o pipefail
cd "${0:A:h:h}"
source ../.venv/bin/activate
mp4='../../output/一粒沙的宇宙史-前142秒-v21.mp4'
python checks/length.py "$mp4" | tee reviews/clockFinal.txt
python sync.py "$mp4" > reviews/compare.txt
python checks/editorcheck.py "$mp4" > reviews/check.txt
python checks/seams.py "$mp4" > reviews/finalSeams.txt
python checks/track.py "$mp4" hero > reviews/finalTrack.txt
python checks/cadence.py "../../output/一粒沙的宇宙史-前110秒-v20.mp4" "$mp4" > reviews/finalCadence.txt
ffmpeg -nostdin -hide_banner -i "$mp4" -vn -af ebur128=peak=true -f null - 2>&1|tail -15 > reviews/audio.txt
ffmpeg -v error -xerror -i "$mp4" -f null -
tail -12 reviews/check.txt
tail -5 reviews/compare.txt
grep -E 'Peak| I:' reviews/audio.txt
