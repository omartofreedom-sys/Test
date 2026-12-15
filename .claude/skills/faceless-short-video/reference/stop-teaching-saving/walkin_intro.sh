#!/bin/bash
# Walk-in intro as shipped (Grandpa, Stop Teaching Saving First). Run in the walkin/ dir; R = the talking render.
# Walk source 1.5-5.7 s (frames 36-137) -> 4.04 s; voice = render [0,2.42]+[2.62,2.76] ending at 4.04; xfade into render 2.51-2.76.
# The body is the render trimmed at 2.76 s (ffmpeg -i avatar_raw.mp4 -ss 2.76 ...), built with build_saving.py.
R=../saving/avatar_raw.mp4
ffmpeg -v error -y -i grandpa_walkin.mp4 -i $R -f lavfi -i anoisesrc=color=brown:amplitude=0.0025:sample_rate=48000:d=4.04 -filter_complex "
[0:v]trim=start_frame=36:end_frame=137,setpts=N/25/TB,fps=25,pad=1080:1920:0:15,fillborders=top=15:bottom=16:mode=smear,setsar=1,format=yuv420p,settb=1/25[w];
[1:v]trim=2.51:2.76,setpts=PTS-STARTPTS,fps=25,setsar=1,format=yuv420p,settb=1/25[r];
[w][r]xfade=transition=fade:duration=0.25:offset=3.79[v0];[v0]subtitles=hook2.ass:fontsdir=../fonts/ttf[v];
[0:a]atrim=1.5:5.7,asetpts=PTS-STARTPTS,aresample=48000,atempo=1.04167,volume='if(lt(t,1.3),0.316,0.18)':eval=frame,aformat=channel_layouts=stereo[f];
[1:a]atrim=0:2.42,asetpts=PTS-STARTPTS,afade=t=out:st=2.40:d=0.02[a1];[1:a]atrim=2.62:2.76,asetpts=PTS-STARTPTS,afade=t=in:d=0.02[a2];
[a1][a2]concat=n=2:v=0:a=1,highpass=f=70,acompressor=threshold=-20dB:ratio=2.5:attack=8:release=120,aresample=48000,aformat=channel_layouts=stereo,adelay=1480:all=1[vo];
[2:a]aformat=channel_layouts=stereo[rt];
[f][vo][rt]amix=inputs=3:normalize=0:duration=longest,atrim=0:4.04,volume=8.3dB,alimiter=limit=0.75:level=false[a]" \
 -map "[v]" -map "[a]" -c:v libx264 -crf 17 -preset slow -r 25 -c:a aac -b:a 192k -ar 48000 intro.mp4
ffmpeg -v error -y -i intro.mp4 -i ../saving/body.mp4 -filter_complex "[0:v][0:a][1:v][1:a]concat=n=2:v=1:a=1[v][a]" \
 -map "[v]" -map "[a]" -c:v libx264 -crf 17 -preset slow -pix_fmt yuv420p -r 25 -c:a aac -b:a 192k -ar 48000 -movflags +faststart master.mp4
