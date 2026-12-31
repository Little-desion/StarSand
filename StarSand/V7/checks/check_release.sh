#!/bin/zsh
set -eu
source ../.venv/bin/activate
movie="$1"
./checks/playback "$movie" > checks/player.log &
player=$!
ffmpeg -nostats -i "$movie" -vn -af ebur128=peak=true -f null - 2>checks/levels.txt
python sync.py "$movie" >checks/sync.txt
python review.py "$movie" release-diff >checks/release-metrics.txt
python checks/compare.py "$movie" >checks/compare.txt
python checks/advance.py "$movie" >checks/release-motion.txt
wait $player
python checks/contact.py 4 282 delivered
tail -8 checks/player.log
cat checks/sync.txt checks/compare.txt checks/release-metrics.txt
tail -14 checks/levels.txt
awk '{print $1,$2,$3,$6,$9,$12}' checks/release-motion.txt
