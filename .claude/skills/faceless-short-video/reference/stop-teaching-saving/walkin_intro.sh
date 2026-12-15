#!/bin/bash
# Walk-in intro as shipped (Grandpa, Stop Teaching Saving First). Run in the walkin/ dir; R = the talking render.
# v2 (user: "Grandpa talking is delayed"): the voice starts at frame 0. The whole hook (render 0.08-4.56, pause 2.42-2.62 cut)
# plays over the walk + sit; walk frames 30-137 -> 4.28 s; xfade into render 4.67-4.92; he is on camera from "Now... saving matters".
# The body is the render trimmed at 4.92 s (ffmpeg -i avatar_raw.mp4 -ss 4.92 ...), built with build_saving.py (script from "Now").
R=../saving/avatar_raw.mp4
ffmpeg -v error -y -i grandpa_walkin.mp4 -i $R -f lavfi -i anoisesrc=color=brown:amplitude=0.0025:sample_rate=48000:d=4.28 -filter_complex "
[0:v]trim=start_frame=30:end_frame=137,setpts=N/25/TB,fps=25,pad=1080:1920:0:15,fillborders=top=15:bottom=16:mode=smear,setsar=1,format=yuv420p,settb=1/25[w];
[1:v]trim=4.67:4.92,setpts=PTS-STARTPTS,fps=25,setsar=1,format=yuv420p,settb=1/25[r];
[w][r]xfade=transition=fade:duration=0.25:offset=4.03[v0];[v0]subtitles=hook2.ass:fontsdir=../fonts/ttf[v];
[0:a]atrim=1.25:5.7,asetpts=PTS-STARTPTS,aresample=48000,atempo=1.04167,volume=0.2,aformat=channel_layouts=stereo[f];
[1:a]atrim=0.08:2.42,asetpts=PTS-STARTPTS,afade=t=in:d=0.01,afade=t=out:st=2.32:d=0.02[a1];[1:a]atrim=2.62:4.56,asetpts=PTS-STARTPTS,afade=t=in:d=0.02,afade=t=out:st=1.91:d=0.03[a2];
[a1][a2]concat=n=2:v=0:a=1,highpass=f=70,acompressor=threshold=-20dB:ratio=2.5:attack=8:release=120,aresample=48000,aformat=channel_layouts=stereo[vo];
[2:a]aformat=channel_layouts=stereo[rt];
[f][vo][rt]amix=inputs=3:normalize=0:duration=longest,atrim=0:4.28,volume=8.7dB,alimiter=limit=0.75:level=false[a]" \
 -map "[v]" -map "[a]" -c:v libx264 -crf 17 -preset slow -r 25 -c:a aac -b:a 192k -ar 48000 intro.mp4
ffmpeg -v error -y -i intro.mp4 -i ../saving/body.mp4 -filter_complex "[0:v][0:a][1:v][1:a]concat=n=2:v=1:a=1[v][a]" \
 -map "[v]" -map "[a]" -c:v libx264 -crf 17 -preset slow -pix_fmt yuv420p -r 25 -c:a aac -b:a 192k -ar 48000 -movflags +faststart master.mp4
