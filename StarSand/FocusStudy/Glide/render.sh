set -e
v1='../../../output/一粒沙的宇宙史-跟拍试镜.mp4'
v2='../../../output/一粒沙的宇宙史-贴沙跟拍试镜.mp4'
ab='../../../output/一粒沙的宇宙史-运镜对照.mp4'
python cine.py -W 1920 --aa 4 -o "$v2"
checks/play "$v2" > checks/playback.log &
viewer=$!
ffmpeg -nostdin -loglevel error -y -i "$v1" -i "$v2" -filter_complex '[0:v]scale=1280:720:flags=lanczos,pad=1280:728:0:0:color=0x101317[a];[1:v]scale=1280:720:flags=lanczos[b];[a][b]vstack=inputs=2[v]' -map '[v]' -an -c:v libx264 -preset fast -crf 16 -pix_fmt yuv420p -g 30 -colorspace bt709 -color_trc bt709 -color_primaries bt709 -movflags +faststart "$ab"
wait $viewer
python cine.py -W 1280 --part check > checks/coverage.txt
cat checks/coverage.txt;tail -n 7 checks/playback.log;ls -lh "$v2" "$ab"

