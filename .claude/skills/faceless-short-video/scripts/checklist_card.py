"""Checklist card: rows tick on one by one in sync with the voice (e.g. "how to set a fair price").
usage: python3 checklist_card.py outdir --fonts fonts/ttf --times 0,1.2,3.0,4.6,6.9 \
         --title "KIDS LEARN HOW TO" --rows "COME UP WITH|A BUSINESS IDEA" "SET A|FAIR PRICE" "TALK TO|CUSTOMERS" "TRACK|EVERY DOLLAR"
--times: card-relative seconds when each row ticks, then the card end (one more value than rows).
  Get them from build.py's output word times: DUMPW=W.json, then time = W[word_idx][0] - card_start.
  A first time of 0 means row 1 is already ticked when the card appears.
Rows are "small line|BIG LINE" (small grey-white above, big yellow when ticked).
Writes outdir/s*.png and outdir/checklist.mp4; then: make_card.sh outdir/checklist.mp4 cards/checklist.mp4 0 <end> "scale=1080:1350"
Rows stay below y~470 (of 1350) so 2-line captions at y=640 on screen never cover them (same rule as ladder_card.py)."""
import argparse, subprocess, os
from PIL import Image, ImageDraw, ImageFont
a = argparse.ArgumentParser(); a.add_argument("out"); a.add_argument("--fonts", default="fonts/ttf")
a.add_argument("--times", required=True); a.add_argument("--rows", nargs="+", required=True)
a.add_argument("--title", default="KIDS LEARN HOW TO")
o = a.parse_args(); os.makedirs(o.out, exist_ok=True)
F = o.fonts.rstrip("/") + "/"; W, H = 1080, 1350; Y = "#F7D620"; G = "#3A3E4C"; BG = "#1F2330"
hdr = ImageFont.truetype(F + "Oswald-600.ttf", 44); small = ImageFont.truetype(F + "Oswald-600.ttf", 44)
big = ImageFont.truetype(F + "Oswald-700.ttf", 78)
rows = [r.split("|") for r in o.rows]; n = len(rows)
top, bot = 650, 1140  # bottom row must clear the 5% push-in crop of make_card
step = (bot - top) / max(1, n - 1) if n > 1 else 0
ys = [int(top + step * i) for i in range(n)]
def draw(state):
    c = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(c)
    d.text((W // 2, 505), o.title, font=hdr, fill="#9CA0AE", anchor="mm")
    d.line((90, 545, 990, 545), fill="#2A2D38", width=3)
    for i, (sm, bg) in enumerate(rows):
        y = ys[i]; on = state > i
        bx, s = 150, 92
        d.rounded_rectangle((bx, y - s // 2, bx + s, y + s // 2), radius=16, outline=Y if on else G, width=8,
                            fill="#2B2F3D" if on else None)
        if on:
            d.line([(bx + 20, y + 2), (bx + 40, y + 24), (bx + 76, y - 26)], fill=Y, width=14, joint="curve")
        d.text((300, y - 34), sm, font=small, fill="white" if on else G, anchor="lm")
        d.text((300, y + 28), bg, font=big, fill=Y if on else G, anchor="lm")
    return c
t = [float(x) for x in o.times.split(",")]
assert len(t) == n + 1, "need one time per row plus the end time"
frames = [(0.0, 0)] if t[0] > 0 else []
frames += [(t[i], i + 1) for i in range(n)]
with open(f"{o.out}/list.txt", "w") as f:
    for k, (st, state) in enumerate(frames):
        end = frames[k + 1][0] if k + 1 < len(frames) else t[-1]
        draw(state).save(f"{o.out}/s{k}.png"); f.write(f"file 's{k}.png'\nduration {end - st:.3f}\n")
    f.write(f"file 's{len(frames) - 1}.png'\n")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-i", f"{o.out}/list.txt", "-vf", "fps=30,format=yuv420p",
                "-c:v", "libx264", "-crf", "14", f"{o.out}/checklist.mp4"], check=True)
print("checklist:", f"{o.out}/checklist.mp4")
