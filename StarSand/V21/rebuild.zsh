#!/bin/zsh
# Recreate the two text-free plates and both stems for the 142 s edit.
set -euo pipefail
cd "${0:A:h}"
source ../.venv/bin/activate
mkdir -p render checks reviews
for i in Light Orbit Summit Prism Temper Monocrystal Fabric; do
  [[ -f render/$i.mp4 ]] || ln -s "../../V20/render/$i.mp4" render/
done
python camera.py --first 1200 --last 1500 -W 1920 --aa 5 -o render/Slope.mp4
./assemble.zsh
python matter.py
python pulse.py --first 3300 --last 3630 -W 1920 --aa 5 -o render/Weave.mp4
./through.zsh
python touch.py > reviews/ride.txt
python halfbeat.py > reviews/sound.txt
python checks/trace.py > reviews/trajectory.txt
python checks/cadence.py ../V20/render/Filament110.mp4 render/Filament110.mp4 > reviews/cadence.txt
