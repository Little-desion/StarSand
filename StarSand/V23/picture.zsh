#!/bin/zsh
set -euo pipefail
cd "${0:A:h}"
source ../.venv/bin/activate
# Each seam uses an IDR at the exact frame. No duplicate frames or crossfades.
(
cd render
ffmpeg -y -v error -nostdin -i ../../V22/render/Light.mp4 -frames:v 150 -c:v copy Start150.mp4
ffmpeg -y -v error -nostdin -ss 2.933333333 -i ../../V22/render/Orbit.mp4 -c:v copy Vein362.mp4
cat > lens.txt <<'EOF'
file 'Start150.mp4'
duration 5.000000
file 'Salt268.mp4'
duration 8.933333
file 'Vein362.mp4'
duration 12.066667
file '../../V22/render/Summit.mp4'
duration 7.000000
file '../../V22/render/Crest.mp4'
duration 5.000000
file 'Breeze450.mp4'
duration 15.000000
file '../../V22/render/Glass.mp4'
duration 8.000000
file '../../V22/render/Prism.mp4'
duration 7.000000
file '../../V22/render/Temper.mp4'
duration 6.000000
file '../../V22/render/Monocrystal.mp4'
duration 20.000000
file '../../V22/render/Fabric.mp4'
duration 16.000000
EOF
ffmpeg -v error -y -nostdin -f concat -safe 0 -i lens.txt -map 0:v -c copy -movflags +faststart Glass110.mp4
for q in Glass110 Collapse32 Unbroken38;do print "file '$q.mp4'";done > picture.txt
ffmpeg -nostdin -v error -y -f concat -safe 0 -i picture.txt -map 0:v:0 -c copy -movflags +faststart Journey180.mp4
for f in Glass110 Collapse32 Unbroken38 Journey180;do ffprobe -v error -show_entries stream=width,height,nb_frames,duration -of csv "$f.mp4"; stat -Lf '%z bytes' "$f.mp4";done
)
python checks/length.py render/Journey180.mp4 >reviews/clockPlate.txt
python checks/track.py render/Glass110.mp4 mineral23 > reviews/mineral.txt
python checks/seams.py render/Journey180.mp4 >reviews/joins.txt
cat reviews/clockPlate.txt
grep -E '(  5\.00|  7\.50| 13\.93| 38\.00| 46\.00|142\.00|153\.00|164\.00|empty|repeats)' reviews/joins.txt
date

