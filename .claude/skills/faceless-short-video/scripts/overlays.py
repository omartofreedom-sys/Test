
# ---------- extra overlays (progress badge, question screen, crossed-out phrase, counter) ----------
hdr = hdr.replace("\n[Events]", f"Style: BDG,Oswald,76,{YEL},{YEL},&H20000000,&H20000000,1,0,0,0,100,100,1,0,3,14,0,5,0,0,0,1\nStyle: DIM,Oswald,40,&H00000000,&H00000000,&H00000000,&H00000000,0,0,0,0,100,100,0,0,1,0,0,7,0,0,0,1\n\n[Events]", 1)
def badge(txt, t0, t1, x=195, y=485):
    ev.append(f"Dialogue: 1,{ts(t0)},{ts(t1)},BDG,,0,0,0,," + "{\\pos(%d,%d)}" % (x, y) + txt)
def question(label, i0, n, lines, y0=760, step=185):
    """dim the presenter and put the whole question on screen, each line appearing as it is spoken"""
    t0 = W[i0][0] - 0.04; t1 = W[i0 + n][0]
    ev.append(f"Dialogue: 2,{ts(t0)},{ts(t1)},DIM,,0,0,0,," + "{\\pos(0,0)\\fad(100,0)\\1a&H2E&\\p1}m 0 0 l 1080 0 1080 1920 0 1920")
    ev.append(f"Dialogue: 3,{ts(t0)},{ts(t1)},T3,,0,0,0,," + "{\\pos(540,%d)\\fnPlayfair Display\\b0\\i0\\fs84}" % (y0 - 175) + label)
    for off, txt in lines:
        ev.append(f"Dialogue: 3,{ts(W[i0 + off][0])},{ts(t1)},T2,,0,0,0,," + "{\\pos(540,%d)\\fnOswald\\b1\\i0\\fs150}" % (y0 + step * [l[0] for l in lines].index(off)) + txt)
def strike(txt, t0, t1, y):
    """the old phrase, greyed, with a red line drawn through it"""
    g_ = ImageFont.truetype(f"{FONTS}/Oswald-700.ttf", 108).getlength(txt) * 0.60; fs_ = 108 if g_ <= 740 else int(108 * 740 / g_); w = g_ * fs_ / 108 + 40
    x0 = 540 - w / 2; x1 = 540 + w / 2
    ev.append(f"Dialogue: 1,{ts(t0)},{ts(t1)},T2,,0,0,0,," + "{\\pos(540,%d)\\fnOswald\\b1\\fs%d\\c&HB8B8B8&}" % (y, fs_) + txt)
    ev.append(f"Dialogue: 2,{ts(t0)},{ts(t1)},DIM,,0,0,0,," + "{\\pos(0,0)\\c&H2A2AE0&\\clip(%d,0,%d,1920)\\t(120,380,\\clip(%d,0,%d,1920))\\p1}" % (x0, x0 + 1, x0, x1) + "m %d %d l %d %d %d %d %d %d" % (x0, y - 2, x1, y - 2, x1, y + 7, x0, y + 7))
def counter(txt, t0, t1):
    badge("{\\fs92}" + txt, t0, t1, 540, 1420)
