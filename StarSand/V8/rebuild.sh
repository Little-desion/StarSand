#!/bin/zsh
set -eu
cd "${0:A:h}"
source ../.venv/bin/activate
mkdir -p render/movement checks
test -s ../V7/render/Surge18.mp4
python peaks.py
python relief.py
python glyphs.py
python cine.py -W 1920 --first 540 --last 675 --aa 4 -o render/02-Wind.mp4
python cine.py -W 1920 --first 675 --last 851 --aa 3 -o render/03-Ember.mp4
python cine.py -W 1920 --first 851 --last 1152 --aa 4 -o render/04-Crest.mp4
python cine.py -W 1920 --first 1152 --last 1440 --aa 4 -o render/05-Sea.mp4
python music.py
python mix.py
swiftc checks/playback.swift -o checks/playback
zsh join.sh
