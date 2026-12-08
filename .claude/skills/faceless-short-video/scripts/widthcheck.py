"""Render every distinct caption event in caps.ass with libass (wrapping off) and measure real width."""
import re, subprocess, sys, numpy as np
from PIL import Image
ASS, FONTS, TMP = sys.argv[1], sys.argv[2], sys.argv[3]
src = open(ASS).read(); hdr = src[:src.index('[Events]')].replace('WrapStyle: 0', 'WrapStyle: 2')
ev = [l.rstrip('\n').split(',', 9) for l in src.splitlines() if l.startswith('Dialogue')]
uniq = {}
for p in ev: uniq.setdefault(re.sub(r'\\pos\(540,\d+\)', lambda m: '\\pos(540,960)', p[9]), p[3])
items = list(uniq.items()); bad = 0
body = "\n".join(f"Dialogue: 0,{j//3600}:{j%3600//60:02d}:{j%60:02d}.00,{j//3600}:{j%3600//60:02d}:{j%60:02d}.90,{st},,0,0,0,,{t}" for j, (t, st) in enumerate(items))
open(f"{TMP}/all.ass", "w").write(hdr + "[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n" + body + "\n")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", f"color=black:s=1080x1920:d={len(items)}:r=1",
                "-vf", f"ass={TMP}/all.ass:fontsdir={FONTS}", "-vsync", "0", f"{TMP}/r_%03d.png"], check=True)
mx = (0, '')
for j, (t, st) in enumerate(items):
    a = np.asarray(Image.open(f"{TMP}/r_{j+1:03d}.png").convert("RGB")).astype(int)
    m = (a[:, :, 0] > 120) & (a[:, :, 1] > 100); xs = np.where(m.any(0))[0]
    w = xs[-1] - xs[0] + 1 if len(xs) else 0; txt = re.sub(r'\{[^}]*\}', '', t)
    mx = max(mx, (w, txt))
    if w > 840: bad += 1; print(f"  {w}px  {txt}")
print(f"{len(items)} distinct captions rendered; widest {mx[0]}px ({mx[1]}); {bad} over 840px")
