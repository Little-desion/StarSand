#!/bin/zsh
# Recompute only the plates and the stems changed in this version.
# Existing masters in output and previous versions are not rewritten.
set -euo pipefail
cd "${0:A:h}"
source ../.venv/bin/activate
mkdir -p render checks reviews studies
function provision_sand_source {
    [[ -e $1 ]] || ln -s "$2" "$1"
}
for name in assets cache.bin scene.npz;do provision_sand_source "$name" "../V22/$name";done
provision_sand_source render/matter.bin ../../V22/render/matter.bin
provision_sand_source checks/throws.npy ../../V11/checks/throws.npy
provision_sand_source render/Collapse32.mp4 ../../V22/render/Collapse32.mp4
python returnscore.py >checks/music2.log
python presence.py >reviews/stage.txt
./part23.zsh Unbroken38 142 180 5
./both.zsh
python home.py >reviews/turn.txt
python matrix.py >reviews/instances.txt
