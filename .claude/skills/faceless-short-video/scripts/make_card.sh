#!/bin/bash
# Make a 4:5 rounded B-roll "card" (875x1094, r=30) centered on a black 1080x1920 frame, with a slow push-in.
# usage: make_card.sh <in.mp4|in.png> <out.mp4> <start_s> <dur_s> [crop_filter]
#   crop_filter default: scale=1080:-2,crop=1080:1350:0:285   (center 4:5 of a 9:16 source)
#   e.g. bottom-weighted crop to hide a face: scale=1080:-2,crop=1080:1350:0:570
# Card duration MUST be >= the time it is on screen (build.py asserts this).
set -e
IN=$1; OUT=$2; SS=$3; DUR=$4; CROP=${5:-"scale=1080:-2,crop=1080:1350:0:285"}
DIR=$(dirname "$OUT"); mkdir -p "$DIR"; MASK=${MASK:-$DIR/../mask.png}
if [ ! -f "$MASK" ]; then python3 -c "
from PIL import Image, ImageDraw
m=Image.new('L',(875,1094),0); ImageDraw.Draw(m).rounded_rectangle((0,0,874,1093),radius=30,fill=255); m.save('$MASK')"; fi
LOOP=""; case "$IN" in *.png|*.jpg) LOOP="-loop 1"; SS=0;; esac
# zoom starts at 880 (> crop 875) so the crop never exceeds the frame; setsar=1 avoids concat SAR mismatches
ffmpeg -v error -y $LOOP -ss "$SS" -t "$DUR" -i "$IN" -i "$MASK" -f lavfi -i color=black:s=1080x1920:r=30 -filter_complex \
"[0:v]setpts=PTS-STARTPTS,$CROP,scale=w='trunc(880*(1+0.05*t/$DUR)/2)*2':h=-2:eval=frame,crop=875:1094,setsar=1,format=rgba[c];[c][1:v]alphamerge[r];[2:v][r]overlay=(W-w)/2:(H-h)/2:shortest=1,fps=30,format=yuv420p" \
-an -t "$DUR" -c:v libx264 -preset veryfast -crf 18 "$OUT"
echo "card: $OUT"
