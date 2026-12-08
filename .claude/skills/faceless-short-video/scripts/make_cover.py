"""Make a 1080x1920 cover (TikTok/Reels/Shorts) from a presenter frame + 2-line headline in the caption style.
usage: python3 make_cover.py frame.png out.jpg "Teach your kid to" "COUNT MONEY" [FONTS dir]
Grab the frame first: ffmpeg -ss <t> -i avatar_raw.mp4 -frames:v 1 frame.png  (pick a smile, eyes open, mouth closed).
Writes out.jpg plus out_qa.png showing the shared safe band (rows 480-1350), the centre play icon and the 3:4 grid crop."""
import sys, os
from PIL import Image, ImageDraw, ImageFont
src, out, top, big = sys.argv[1:5]
F = sys.argv[5] if len(sys.argv) > 5 else os.environ.get("FONTS", "fonts/ttf")
im = Image.open(src).convert("RGB").resize((1080, 1920)); W, H = im.size
g = Image.new("L", (W, H), 0); gd = ImageDraw.Draw(g)
for y in range(880, 1560):  # dark gradient behind the headline
    gd.line([(0, y), (W, y)], fill=int(170 * min(1, (y - 880) / 180) * min(1, (1560 - y) / 140)))
im = Image.composite(Image.new("RGB", (W, H)), im, g); d = ImageDraw.Draw(im); YEL = (247, 214, 32)
def line(txt, font, size, cy, maxw=900):
    f = ImageFont.truetype(f"{F}/{font}", size)
    while d.textlength(txt, font=f) > maxw: size -= 4; f = ImageFont.truetype(f"{F}/{font}", size)
    b = d.textbbox((0, 0), txt, font=f, stroke_width=7); w, h = b[2] - b[0], b[3] - b[1]
    d.text(((W - w) / 2 - b[0] + 5, cy - h / 2 - b[1] + 7), txt, font=f, fill=(0, 0, 0), stroke_width=7, stroke_fill=(0, 0, 0))
    d.text(((W - w) / 2 - b[0], cy - h / 2 - b[1]), txt, font=f, fill=YEL, stroke_width=7, stroke_fill=(0, 0, 0))
line(top, "PlayfairDisplay-Italic.ttf", 112, 1105); line(big, "Oswald-700.ttf", 215, 1255)
im.save(out, quality=92)
q = im.copy(); qd = ImageDraw.Draw(q)
qd.rectangle([0, 480, W - 1, 1350], outline=(0, 255, 0), width=6); qd.rectangle([440, 860, 640, 1060], outline=(255, 0, 0), width=6)
qd.rectangle([0, 240, W - 1, 1680], outline=(0, 160, 255), width=6); q.save(os.path.splitext(out)[0] + "_qa.png")
