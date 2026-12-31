#!/bin/zsh
set -eu
cd "${0:A:h}"
source ../.venv/bin/activate
mkdir -p render checks reviews
for i in Light.mp4 Orbit.mp4 Approach.mp4 Glide.mp4 Firing.mp4 FinalMix.wav Score.wav Foley.wav
do
   [[ -f render/$i ]] || ln -s "../../V16/render/$i" render/$i
done
ffmpeg -v error -y -i render/Approach.mp4 -map 0:v -frames:v 330 -c copy render/Summit.mp4
ffmpeg -v error -y -i render/Firing.mp4 -map 0:v -frames:v 210 -c copy render/Prism.mp4
python camera.py --first 1110 --last 1380 --aa 5 -W 1920 -o render/Spindrift.mp4
python camera.py --first 2040 --last 2220 --aa 6 -W 1920 -o render/Temper.mp4
python advance.py --first 2220 --last 2820 --aa 6 -W 1920 -o render/Monocrystal.mp4
python advance.py --first 2820 --last 3300 --aa 8 -W 1920 -o render/Fabric.mp4
./assemble.zsh
