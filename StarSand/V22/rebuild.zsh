#!/bin/zsh
# Rebuild the accepted V22 plates and effects in this project.
set -euo pipefail
cd "${0:A:h}"
source ../.venv/bin/activate
mkdir -p reviews render checks edit/compositions
function keepSource() {
  if [[ ! -e $1 ]] && [[ ! -L $1 ]]; then ln -s "$2" "$1"; fi
}
for i in assets cache.bin scene.npz;do keepSource "$i" "../V21/$i";done
for i in Light Orbit Summit Prism Temper Monocrystal Fabric; do
  keepSource "render/$i.mp4" "../../V21/render/$i.mp4"
done
keepSource render/matter.bin ../../V21/render/matter.bin
keepSource render/Score.wav ../../V21/render/Score.wav
python camera.py --first 1140 --last 1590 -W 1920 --aa 4 -o render/Following.mp4
./assemble.zsh
python pulse.py -W 1920 --aa 3 --first 3300 --last 4260 -o render/Collapse32.mp4
./last.zsh
python slope_sound.py >reviews/balance.txt
python checks/poses.py >reviews/trajectory.txt
python checks/track.py render/Filament110.mp4 line22 >reviews/line22.txt
python checks/currents.py >reviews/motion.txt
python checks/seams.py render/Journey142.mp4 >reviews/pictureSeams.txt

