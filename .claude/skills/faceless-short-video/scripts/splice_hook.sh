#!/usr/bin/env bash
# Replace the opening of a presenter render with a newly rendered line (no full re-render).
# usage: splice_hook.sh new_hook.mp4 avatar_raw.mp4 CUT_S out.mp4
#   CUT_S = time in avatar_raw inside the silence before the first word you keep
#   (find it with an energy profile: frames under about -70 dB).
# The hook's last frame is held 0.12 s, so build.py's silence cut (keeps 140 ms after a word)
# swallows the join and the jump lands on a normal cut.
set -euo pipefail
HOOK=$1; RAW=$2; CUT=$3; OUT=$4
HD=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$HOOK")
PADEND=$(python3 -c "print(round($HD+0.12,3))")
ffmpeg -v error -y -i "$HOOK" -i "$RAW" -filter_complex \
 "[0:v]tpad=stop_mode=clone:stop_duration=0.12,setpts=PTS-STARTPTS,fps=25[v0];\
[0:a]apad=pad_dur=0.12,atrim=0:$PADEND,asetpts=PTS-STARTPTS[a0];\
[1:v]trim=start=$CUT,setpts=PTS-STARTPTS[v1];[1:a]atrim=start=$CUT,asetpts=PTS-STARTPTS[a1];\
[v0][a0][v1][a1]concat=n=2:v=1:a=1[v][a]" -map "[v]" -map "[a]" \
 -c:v libx264 -crf 12 -preset medium -pix_fmt yuv420p -r 25 -c:a aac -b:a 256k -ar 48000 "$OUT"
echo "spliced -> $OUT ($(ffprobe -v error -show_entries format=duration -of csv=p=0 "$OUT") s); join at ${PADEND}s"
