#!/bin/zsh
set -eu
cd "${0:A:h}"
source ../.venv/bin/activate
mkdir -p render checks reviews
for i in Light.mp4 Orbit.mp4 Approach.mp4 Glide.mp4 Prism.mp4 Temper.mp4 Monocrystal.mp4 Fabric.mp4 Score.wav Foley.wav FinalMix.wav Summit.mp4;do
 [[ -f "render/$i" ]] || ln -s "../../V18/render/$i" render/
done
python camera.py --first 990 --last 1380 -W 1920 --aa 5 -o render/Crosswind.mp4
cp ../V18/render/{RidgeWind,ReviewMix}.wav render/
./assemble.zsh
