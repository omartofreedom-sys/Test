"""Make a 1080x1920 cover/thumbnail (TikTok/Reels/Shorts) from a presenter frame + the video's HOOK, in the caption style.
usage: python3 make_cover.py frame.png out.jpg "b:190:WHAT HAPPENS" "i:104:when your kid never learns" "b:150:TO COUNT MONEY?" [--fonts DIR] [--white]
each line = style:size:text   style b = Oswald Bold caps, s = Oswald SemiBold, i = Playfair Display upright (Regular 400; no italics since Dec 20)
Use the hook's exact words; make its punch words the biggest line (match how the hook is captioned in the video).
Grab the frame first: ffmpeg -ss <t> -i avatar_raw.mp4 -frames:v 1 frame.png  (smile, eyes open, mouth closed).
Lines auto-shrink to 900 px wide and stack so the block ends at row 1335 (inside the band all platforms show: 480-1350).
Also writes out_qa.png with the safe band, centre play icon and 3:4 grid crop drawn on."""
import sys, os
from PIL import Image, ImageDraw, ImageFont
args = sys.argv[1:]; F = os.environ.get("FONTS", "fonts/ttf")
if "--fonts" in args: i = args.index("--fonts"); F = args[i + 1]; del args[i:i + 2]
COL = (247, 214, 32)  # caption yellow (Money Grandpa); --white for the Money Auntie
if "--white" in args: args.remove("--white"); COL = (255, 255, 255)
src, out, specs = args[0], args[1], [a.split(":", 2) for a in args[2:]]
FONT = {"b": "Oswald-700.ttf", "s": "Oswald-600.ttf", "i": "PlayfairDisplay-400.ttf"}
im = Image.open(src).convert("RGB").resize((1080, 1920)); W, H = im.size; d = ImageDraw.Draw(im)
lines = []
for st, size, txt in specs:
    size = int(size); f = ImageFont.truetype(f"{F}/{FONT[st]}", size)
    while d.textlength(txt, font=f) > 900: size -= 4; f = ImageFont.truetype(f"{F}/{FONT[st]}", size)
    b = d.textbbox((0, 0), txt, font=f, stroke_width=7); lines.append((txt, f, b))
GAP, BOTTOM = 22, 1335
total = sum(b[3] - b[1] for _, _, b in lines) + GAP * (len(lines) - 1); top = BOTTOM - total
g = Image.new("L", (W, H), 0); gd = ImageDraw.Draw(g); g0, g1 = top - 150, min(H, BOTTOM + 170)
for y in range(g0, g1):  # dark gradient behind the text block
    gd.line([(0, y), (W, y)], fill=int(175 * min(1, (y - g0) / 170) * min(1, (g1 - y) / 140)))
im = Image.composite(Image.new("RGB", (W, H)), im, g); d = ImageDraw.Draw(im); YEL = COL
y = top
for txt, f, b in lines:
    w, h = b[2] - b[0], b[3] - b[1]; x = (W - w) / 2 - b[0]
    d.text((x + 5, y - b[1] + 7), txt, font=f, fill=(0, 0, 0), stroke_width=7, stroke_fill=(0, 0, 0))
    d.text((x, y - b[1]), txt, font=f, fill=YEL, stroke_width=7, stroke_fill=(0, 0, 0)); y += h + GAP
im.save(out, quality=92)
q = im.copy(); qd = ImageDraw.Draw(q)
qd.rectangle([0, 480, W - 1, 1350], outline=(0, 255, 0), width=6); qd.rectangle([440, 860, 640, 1060], outline=(255, 0, 0), width=6)
qd.rectangle([0, 240, W - 1, 1680], outline=(0, 160, 255), width=6); q.save(os.path.splitext(out)[0] + "_qa.png")
print(f"text block rows {top}-{BOTTOM}")
