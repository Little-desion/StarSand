#!/bin/zsh
set -eu
set -o pipefail
cd "${0:A:h:h}"
source ../.venv/bin/activate
mp4='../../output/一粒沙的宇宙史-前110秒-v20.mp4'
python checks/timestamps.py "$mp4" | tee reviews/clockFinal.txt
python sync.py "$mp4" > reviews/compare.txt
python checks/editorcheck.py "$mp4" > reviews/check.txt
ffmpeg -hide_banner -i "$mp4" -vn -af ebur128=peak=true -f null - 2>&1|tail -15 > reviews/audio.txt
ffmpeg -v error -ss 33 -i "$mp4" -t 13 -an -vf "signalstats,metadata=mode=print:file=reviews/signal.txt" -f null -
cat reviews/check.txt
tail -5 reviews/compare.txt
grep -E 'Peak| I:' reviews/audio.txt

python checks/range.py "$mp4" > reviews/range.txt
python checks/gusts.py "$mp4" > reviews/gusts.txt
