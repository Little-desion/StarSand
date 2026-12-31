#!/bin/zsh
set -eu
set -o pipefail
cd "${0:A:h}"
source ../.venv/bin/activate
# The source cuts are not on IDRs. Only the two small edge sections need re-encoding.
edge() {
 ffmpeg -y -nostdin -v error -ss "$1" -i "../V20/render/$2.mp4" -frames:v "$3" -an -c:v libx264 -crf 11 -preset veryfast -g 30 -pix_fmt yuv420p -colorspace bt709 -color_trc bt709 -color_primaries bt709 -movflags +faststart "render/$4.mp4"
}
edge 0 Crosswind 210 Crest
edge 4 Glide 330 Glass
[[ -s render/Slope.mp4 ]]
ffmpeg -v error -y -f concat -safe 0 -i render/join.txt -map 0:v -c copy -movflags +faststart render/Filament110.mp4
python checks/timestamps.py render/Filament110.mp4 >reviews/start.txt
stat -f '%z' render/Filament110.mp4
cat reviews/start.txt

