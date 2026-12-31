#!/bin/zsh
set -euo pipefail
cd "${0:A:h}"
source ../.venv/bin/activate
for k in 1 2 3; do
 first=$((3630+210*(k-1)))
 last=$((first+210))
 python pulse.py --first $first --last $last -W 1920 --aa 2 -o render/Column$k.mp4
 date -u
done
./last.zsh

