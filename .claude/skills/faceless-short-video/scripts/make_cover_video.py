"""Video-style cover: a frame that looks paused from the video, NOT a designed thumbnail (user, 14 Dec 2026:
"make the thumbnails look less thumbnail-like and more like it's from the video").
The hook is drawn with the SAME libass caption styles build.py uses (Oswald / Playfair, black outline + shadow,
same sizes), stacked the way the video captions it. There is no gradient band and no oversized headline.
usage: python3 make_cover_video.py frame.png out.jpg "b:NOBODY CLAPS" "i:for a kid's" "b:FIRST SALE" \
         "s:but it changes" "b:THEM FOREVER" [--fonts DIR] [--white] [--bottom 1335]
  b = T2 Oswald Bold 130 caps, i = T3 Playfair Display upright (Regular 400) 112, no italics (user rule, Dec 20), s = T1 Oswald SemiBold 86 (the video's caption tiers)
  frame.png: a clean frame in the video's own framing (e.g. the whip medium shot: crop 1/1.4 of the frame from
  the whip's top row, scaled to 1080x1920), with a closed-mouth smile and the eyes open.
Text block is bottom-anchored at --bottom (default 1335) so it stays inside rows 480-1350, the band every platform
keeps. Also writes out_qa.png with that band, the centre play icon and the 3:4 grid crop drawn on."""
import sys, os, subprocess, tempfile
args = sys.argv[1:]; F = "fonts/ttf"; col = "&H0020D6F7"; bottom = 1335
if "--fonts" in args: i = args.index("--fonts"); F = args[i + 1]; del args[i:i + 2]
if "--bottom" in args: i = args.index("--bottom"); bottom = int(args[i + 1]); del args[i:i + 2]
if "--white" in args: args.remove("--white"); col = "&H00FFFFFF"
src, out, specs = args[0], args[1], [a.split(":", 1) for a in args[2:]]
TAG = {"b": "{\\fnOswald\\b1\\i0\\fs130}", "i": "{\\fnPlayfair Display\\b0\\i0\\fs112}", "s": "{\\fnOswald SemiBold\\b0\\i0\\fs86}"}
hdr = f"""[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 2

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: T2,Oswald,130,{col},{col},&H00000000,&H80000000,1,0,0,0,100,100,1,0,1,5,3,2,60,60,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
txt = "\\N".join(TAG[st] + t for st, t in specs)
tmp = tempfile.mkdtemp(); ass = f"{tmp}/cover.ass"
open(ass, "w").write(hdr + f"Dialogue: 0,0:00:00.00,0:00:05.00,T2,,0,0,0,,{{\\an2\\pos(540,{bottom})}}{txt}\n")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-t", "0.04", "-i", src, "-vf",
                f"scale=1080:1920,setsar=1,ass={ass}:fontsdir={F}", "-frames:v", "1", "-q:v", "2", out], check=True)
# QA overlay: safe band 480-1350 (green), centre play icon (red), 3:4 profile-grid crop (blue)
from PIL import Image, ImageDraw
im = Image.open(out).convert("RGB"); d = ImageDraw.Draw(im)
d.line((0, 480, 1080, 480), fill=(0, 255, 0), width=4); d.line((0, 1350, 1080, 1350), fill=(0, 255, 0), width=4)
d.rectangle((440, 860, 640, 1060), outline=(255, 0, 0), width=4); d.rectangle((0, 240, 1079, 1680), outline=(0, 140, 255), width=4)
im.save(os.path.splitext(out)[0] + "_qa.png")
print("cover:", out)
