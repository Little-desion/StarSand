#!/bin/zsh
set -eu
cd "${0:A:h}"
source ../.venv/bin/activate
mkdir -p render checks reviews
for i in Light.mp4 Orbit.mp4 Approach.mp4 Glide.mp4 Prism.mp4 Temper.mp4 Monocrystal.mp4 Fabric.mp4 Score.wav Foley.wav FinalMix.wav;do
 [[ -f "render/$i" ]] || ln -s "../../V17/render/$i" render/
done
ffmpeg -v error -y -i render/Approach.mp4 -map 0:v -frames:v 210 -c copy render/Summit.mp4
python camera.py --first 990 --last 1380 -W 1920 --aa 5 -o render/Crosswind.mp4
python windmix.py > reviews/sounds.txt
./assemble.zsh
