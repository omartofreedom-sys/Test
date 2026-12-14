"""Progressive "as a kid -> as an adult" ladder card (rows light up in sync with the voice).
usage: python3 ladder_card.py outdir --fonts fonts/ttf --times 0,1.36,4.64,5.66,8.86,10.74,12.4 \
         --rows "NOTICES|PROBLEMS|SPOTS|OPPORTUNITIES" "OFFERS|HELP|ASKS|FOR MORE" "FINISHES|THE JOB|GETS|HIRED"
--times: card-relative seconds when each half-row lights (kid side, adult side, ...), then the card end.
  If the first time is > 0 the card opens with every row unlit until then (clip length = end time).
  Get them from build.py's output word times: run build.py with DUMPW=W.json (it writes W and exits),
  then time = W[word_idx][0] - card_start.
Writes outdir/s*.png and outdir/ladder.mp4; then: make_card.sh outdir/ladder.mp4 cards/ladder.mp4 0 <end> "scale=1080:1350"
Design keeps card rows below y~470 (of 1350) so 2-line captions at y=640 on screen never cover the rows."""
import argparse, subprocess, os
from PIL import Image, ImageDraw, ImageFont
a = argparse.ArgumentParser(); a.add_argument("out"); a.add_argument("--fonts", default="fonts/ttf")
a.add_argument("--times", required=True); a.add_argument("--rows", nargs="+", required=True)
a.add_argument("--left", default="AS A KID"); a.add_argument("--right", default="AS AN ADULT")
o = a.parse_args(); os.makedirs(o.out, exist_ok=True)
F = o.fonts.rstrip("/") + "/"; W, H = 1080, 1350; Y = "#F7D620"; G = "#3A3E4C"; BG = "#1F2330"
hdr = ImageFont.truetype(F + "Oswald-600.ttf", 44); big = ImageFont.truetype(F + "Oswald-700.ttf", 64); adl = ImageFont.truetype(F + "Oswald-600.ttf", 58)
rows = [r.split("|") for r in o.rows]; ys = [640 + 240 * i for i in range(len(rows))]
def draw(state):
    c = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(c)
    d.text((270, 505), o.left, font=hdr, fill="#9CA0AE", anchor="mm"); d.text((810, 505), o.right, font=hdr, fill="#9CA0AE", anchor="mm")
    d.line((90, 545, 990, 545), fill="#2A2D38", width=3)
    for i, (k1, k2, a1, a2) in enumerate(rows):
        y = ys[i]; kid = state >= 2 * i + 1; ad = state >= 2 * i + 2
        d.text((270, y - 38), k1, font=big, fill=Y if kid else G, anchor="mm"); d.text((270, y + 38), k2, font=big, fill=Y if kid else G, anchor="mm")
        col = "white" if ad else G
        d.line((470, y, 590, y), fill=col, width=10); d.polygon([(590, y - 26), (630, y), (590, y + 26)], fill=col)
        d.text((810, y - 36), a1, font=adl, fill=col, anchor="mm"); d.text((810, y + 36), a2, font=adl, fill=col, anchor="mm")
    return c
t = [float(x) for x in o.times.split(",")]; n = len(t) - 1
assert n == 2 * len(rows), "need one time per half-row plus the end time"
with open(f"{o.out}/list.txt", "w") as f:
    if t[0] > 0:  # card starts before the first cue: show every row unlit until then
        draw(0).save(f"{o.out}/s0.png"); f.write(f"file 's0.png'\nduration {t[0]:.3f}\n")
    for s in range(1, n + 1):
        draw(s).save(f"{o.out}/s{s}.png"); f.write(f"file 's{s}.png'\nduration {t[s] - t[s-1]:.3f}\n")
    f.write(f"file 's{n}.png'\n")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-i", f"{o.out}/list.txt", "-vf", "fps=30,format=yuv420p", "-c:v", "libx264", "-crf", "14", f"{o.out}/ladder.mp4"], check=True)
print("ladder:", f"{o.out}/ladder.mp4")
