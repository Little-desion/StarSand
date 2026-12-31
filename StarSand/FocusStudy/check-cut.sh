set -e
file='../../output/一粒沙的宇宙史-跟拍试镜.mp4'
python cine.py -W 1920 --aa 4 -o "$file"
checks/play "$file" > checks/retake.log
ffmpeg -v error -i "$file" -vf scale=1280:-2 -g 15 -c:v libx264 -crf 17 -preset medium -an -movflags +faststart -y render/guide.mp4
python cine.py -W 1280 --part check > checks/visible.txt
cat checks/visible.txt
tail -6 checks/retake.log
ls -lh "$file" render/guide.mp4
