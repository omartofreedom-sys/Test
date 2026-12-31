import re,sys
src=open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'build_base.py')).read()
def section(s,start,end,new):
    a=s.index(start); b=s.index(end,a)
    return s[:a]+new+s[b:]
def style(s):
    s=s.replace("Style: T2,Oswald,118,","Style: T2,Oswald,130,")
    s=s.replace("Style: T3,Playfair Display,112,{YEL},{YEL},&H00000000,&H80000000,0,1,","Style: T3,Playfair Display,112,{YEL},{YEL},&H00000000,&H80000000,0,0,")
    s=s.replace('"{\\\\fnPlayfair Display\\\\b0\\\\i1}"','"{\\\\fnPlayfair Display\\\\b0\\\\i0}"')
    s=s.replace('2: ("Oswald-700.ttf", 118, 0.60), 3: ("PlayfairDisplay-Italic.ttf", 112, 0.72)','2: ("Oswald-700.ttf", 130, 0.60), 3: ("PlayfairDisplay-400.ttf", 112, 0.72)')
    s=s.replace('"{\\\\fnOswald\\\\b1\\\\i0\\\\fs%d}" % (84 if cta else 118)','"{\\\\fnOswald\\\\b1\\\\i0\\\\fs%d}" % (84 if cta else 130)')
    s=s.replace('"{\\\\fnPlayfair Display\\\\b0\\\\i1\\\\fs%d}"','"{\\\\fnPlayfair Display\\\\b0\\\\i0\\\\fs%d}"')
    return s
def hook(s,nw,lines):
    a=s.index('_he = ts(W[11][0])'); b=s.index('open(f"{D}/caps.ass"',a)
    ys=globals().get('HOOKY') or [1120,1255,1395,1530]
    out=f'_he = ts(W[{nw}][0])\nev = ['
    L=[]
    for (st,txt),y in zip(lines,ys):
        tag='{{\\\\fnOswald\\\\b1\\\\i0\\\\fs130}}' if st==2 else '{{\\\\fnPlayfair Display\\\\b0\\\\i0\\\\fs100}}'
        L.append(f'f"Dialogue: 0,0:00:00.00,{{_he}},T{st},,0,0,0,,{{{{\\\\pos(540,{y})}}}}{tag}{txt}"')
    out+=",\n      ".join(L)+"] + ev\n"
    return s[:a]+out+s[b:]
cfg=sys.argv[1]
exec(open(cfg).read())   # defines CH_SRC, BROLL_SRC, SFX_SRC, NHOOK, HOOK, OUTF
s=style(src)
s=section(s,"CH = [\n","CH = [c for c in CH",CH_SRC)
s=section(s,"iCard = find(","bwin = []",BROLL_SRC)
s=section(s,"sfx = [(f\"{SFXDIR}/beep.mp3\"","if WHIP:",SFX_SRC)
s=hook(s,NHOOK,HOOK)
assert s.count("print('broll'")==1
s=s.replace("print('broll'","# card edges sit half a frame before a 25 fps frame, so tiny timestamp jitter can never put the card and its caption on different frames\nbwin = [(n_, round(a_*25)/25 - 0.02, round(b_*25)/25 - 0.02) for n_, a_, b_ in bwin]\nprint('broll'")
assert s.count('last = "vb"')==1
s=s.replace('last = "vb"','fc.append("[vb]fps=25[vbg]")  # snap to the 25 fps grid so card/caption switch times match output frames\nlast = "vbg"')
assert '\\i1' not in s and 'Italic.ttf' not in s and 'fs118' not in s and ',118,' not in s, [l for l in s.splitlines() if '\\i1' in l or 'fs118' in l]

# --- extras: blank chunks without hold (-2), overlay helpers, bt709 tags
assert s.count('if style == -1: continue')==1
s=s.replace('if style == -1: continue','if style < 0: continue')
HELP=open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'overlays.py')).read()
k='open(f"{D}/caps.ass", "w")'; assert s.count(k)==1
#SHADOW: heavier serif + a soft dark glow behind presenter captions, so they read on cream/pink/champagne clothes
SHADOW='''
hdr = hdr.replace("Style: T3,Playfair Display,112,", "Style: T3,Playfair Display,112,")
ev = [l.replace("Playfair Display\\\\b0", "Playfair Display\\\\b1") for l in ev]
_glow = []
for l in ev:
    m_ = re.search(r"pos\\(540,(\\d+)\\)", l)
    if l.startswith("Dialogue: 0,") and m_ and int(m_.group(1)) >= 1000:
        h_, t_ = l.split(",,0,0,0,,", 1)
        _glow.append(h_ + ",,0,0,0,," + "{\\\\1a&HFF&\\\\3c&H000000&\\\\3a&H50&\\\\4a&HFF&\\\\bord20\\\\blur16\\\\shad0}" + t_)
ev = _glow + ev
'''
s=s.replace(k, HELP+EXTRA_SRC+SHADOW+'\n'+k)
k2='# ---------- 6. ffmpeg graph ----------'; assert s.count(k2)==1
s=s.replace(k2,'if os.environ.get("DRY"): raise SystemExit\n'+k2)
if '"-color_primaries"' not in s:
    assert s.count('"-r", "25",')==1
    s=s.replace('"-r", "25",','"-r", "25", "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709",')
a='''    fc.append(f"[{last}][{j+1}:v]overlay=0:0:enable='between(t,{t0:.3f},{t1:.3f})':eof_action=pass[o{j}]")'''
assert s.count(a)==1
s=s.replace(a,'''    # exact frame count on the 25 fps grid; overlay's enable= can run one frame late, so the card simply starts and ends
    n0_ = round((t0 + 0.02) * 25); n1_ = round((t1 + 0.02) * 25)
    fc.append(f"[{j+1}:v]fps=25,trim=end_frame={n1_-n0_},settb=1/25,setpts=N+{n0_}[c{j}]")
    fc.append(f"[{last}][c{j}]overlay=0:0:eof_action=pass[o{j}]")''')
a='''    inputs += ["-itsoffset", f"{t0:.3f}", "-i", f"{D}/cards/{name}.mp4"]'''
assert s.count(a)==1
s=s.replace(a,'''    inputs += ["-i", f"{D}/cards/{name}.mp4"]''')
a="inputs = [\"-i\", AV]"
assert s.count(a)==1
s=s.replace(a,a+"\nimport json as _j; _j.dump(bwin, open(f\"{D}/bwin.json\", \"w\"))")
s=s.replace('NUM = {','NUM = {"6": "six", "60": "sixty", ')
open(OUTF,'w').write(s); print('wrote',OUTF)
