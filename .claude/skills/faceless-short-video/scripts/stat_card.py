"""Draw a 875x1094 stat card ("1 in 4" style): N figures, K highlighted, a label and a source line.
usage: python3 stat_card.py out.png --total 4 --hit 1 --label "PAID LATE" --source "Source: Federal Reserve, 2026" [--fonts fonts/ttf]
   or: python3 stat_card.py out.png --big "47%" --label "OF ADULTS UNDER 30|GOT HELP PAYING AN EXPENSE" --source "..."
       (--big draws the exact number instead of figures: use it when the stat isn't a clean "1 in N"; "|" splits label lines)
Then: make_card.sh out.png cards/stat.mp4 0 <seconds+0.2>
Always put the real source on screen for any statistic, and verify the number first."""
import argparse
from PIL import Image, ImageDraw, ImageFont
a = argparse.ArgumentParser(); a.add_argument("out"); a.add_argument("--total", type=int, default=4); a.add_argument("--hit", type=int, default=1)
a.add_argument("--label", default=""); a.add_argument("--source", default=""); a.add_argument("--fonts", default="fonts/ttf")
a.add_argument("--big", default=""); a.add_argument("--accent", default="#F7D620"); a.add_argument("--bg", default="#12141C")
o = a.parse_args(); W, H = 875, 1094
c = Image.new("RGB", (W, H), o.bg); d = ImageDraw.Draw(c)
n = 0 if o.big else o.total; gap = W / (o.total + 1); size = min(1.0, 4 / o.total)
if o.big:
    d.text((W / 2, 430), o.big, font=ImageFont.truetype(f"{o.fonts}/Oswald-700.ttf", 300), fill=o.accent, anchor="mm")
    for k, line in enumerate(o.label.split("|")):
        d.text((W / 2, 700 + k * 80), line, font=ImageFont.truetype(f"{o.fonts}/Oswald-700.ttf", 58), fill="#FFFFFF", anchor="mm")
for i in range(n):
    x = gap * (i + 1); y = 560; col = o.accent if i < o.hit else "#464A58"
    d.ellipse((x - 45 * size, y - 190 * size, x + 45 * size, y - 100 * size), fill=col)
    d.rounded_rectangle((x - 75 * size, y - 85 * size, x + 75 * size, y + 120 * size), radius=int(60 * size), fill=col)
if o.label and not o.big: d.text((gap, 790), o.label, font=ImageFont.truetype(f"{o.fonts}/Oswald-700.ttf", 54), fill=o.accent, anchor="mm")
if o.source: d.text((W / 2, 1010), o.source, font=ImageFont.truetype(f"{o.fonts}/Oswald-600.ttf", 34), fill="#C8C8CD", anchor="mm")
c.save(o.out); print("stat card:", o.out)
