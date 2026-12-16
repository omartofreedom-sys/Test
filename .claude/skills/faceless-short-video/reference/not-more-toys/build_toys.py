"""Edit a HeyGen talking-head render into a finished vertical short (captions, jump cuts, B-roll cards, SFX, loudness).
usage:  WORK=<project dir> SCRIPT=<script.txt> python3 build.py avatar.mp4 words.json out.mp4
  words.json = transcribe.py output for avatar.mp4
  expects in WORK: cards/<name>.mp4 (make_card.sh), mask.png (make_card.sh creates it), fonts/ttf, sfx/
PROJECT-SPECIFIC parts to edit per video: section 3 (caption chunks CH), section 4 (B-roll plan BROLL), SFX list in section 6.
The current values are the worked example for the KWW "Counting Money Workbook" script (see reference/).
"""
import sys, json, re, difflib, subprocess, os
# ---- paths (override with env vars) ----
WORK = os.environ.get("WORK", os.getcwd())            # project working dir
FONTS = os.environ.get("FONTS", f"{WORK}/fonts/ttf")  # Oswald-600/700 + PlayfairDisplay-Italic TTFs
SFXDIR = os.environ.get("SFX", f"{WORK}/sfx")          # beep.mp3, clink.mp3 ...
AV, WJ, OUT = sys.argv[1:4]
D = WORK  # cards/, mask.png, caps.ass and cmd.txt live in the project dir

# ---------- 1. align script words to whisper timings ----------
script = open(os.environ.get("SCRIPT", f"{WORK}/script.txt")).read()
stoks = re.findall(r"[A-Za-z0-9'’\-]+", script)
norm = lambda t: re.sub(r"[^a-z0-9]", "", t.lower().replace("’", "'"))
NUM = {"1": "one", "2": "two", "3": "three", "7": "seven", "8": "eight", "12": "twelve", "16": "sixteen", "25": "twentyfive", "4": "four", "5": "five", "30": "thirty", "10": "ten", "35": "thirtyfive"}
ww = json.load(open(WJ))
wn = [NUM.get(norm(w["w"]), norm(w["w"])) for w in ww]
sn = [norm(t) for t in stoks]
T = [None] * len(stoks)
sm = difflib.SequenceMatcher(None, sn, wn, autojunk=False)
for a, b, n in sm.get_matching_blocks():
    for k in range(n):
        T[a + k] = (ww[b + k]["s"], ww[b + k]["e"])
# fill gaps by interpolation between known neighbours
known = [i for i, t in enumerate(T) if t]
for i in range(len(T)):
    if T[i] is None:
        p = max([k for k in known if k < i], default=None)
        q = min([k for k in known if k > i], default=None)
        s0 = T[p][1] if p is not None else 0.0
        e0 = T[q][0] if q is not None else s0 + 0.4
        cnt = (q if q is not None else i + 1) - (p if p is not None else -1) - 1
        pos = i - (p if p is not None else -1) - 1
        step = (e0 - s0) / max(cnt, 1)
        T[i] = (s0 + step * pos, s0 + step * (pos + 1))
print("aligned", len(known), "/", len(stoks), "script words")

# ---------- 2. jump cuts: cut only inside real silence (audio energy), never inside a word ----------
import numpy as np
dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", AV], capture_output=True, text=True).stdout)
pcm = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", AV, "-ac", "1", "-ar", "16000", "-f", "s16le", "-"], capture_output=True).stdout, np.int16).astype(np.float32)
HOP = 160  # 10 ms
fr = pcm[: len(pcm) // HOP * HOP].reshape(-1, HOP)
db = 20 * np.log10(np.sqrt((fr ** 2).mean(1)) + 1e-6)
ref = np.percentile(db, 95)
quiet = db < ref - 38            # 38 dB under loud speech = silence
MIN_SIL, TAIL, HEAD = 0.25, 0.14, 0.07   # keep 140 ms after a word, 70 ms before the next
sil = []; i = 0; n = len(quiet)
while i < n:
    if quiet[i]:
        j = i
        while j < n and quiet[j]: j += 1
        sil.append((i * 0.01, j * 0.01)); i = j
    else:
        i += 1
cuts = [(s0 + TAIL, e0 - HEAD) for s0, e0 in sil if e0 - s0 >= MIN_SIL and s0 > 0.05]
# leading silence: cut up to HEAD before first speech; trailing: keep 0.5 s
segs = []; cur = 0.0
first_sp = next((k * 0.01 for k in range(n) if not quiet[k]), 0.0)
cur = max(0.0, first_sp - HEAD)
for c0, c1 in cuts:
    if c0 <= cur: continue
    if c1 >= dur - 0.3: break
    segs.append([cur, c0]); cur = c1
last_sp = max((k * 0.01 for k in range(n) if not quiet[k]), default=dur)
segs.append([cur, min(dur, last_sp + 0.5)])
segs = [x for x in segs if x[1] - x[0] > 0.05]
offs, acc = [], 0.0
for s, e in segs:
    offs.append(acc); acc += e - s
TOTAL = acc
def remap(t):
    for (s, e), o in zip(segs, offs):
        if t <= e:
            return o + max(0.0, t - s)
    return TOTAL
W = [(remap(s), remap(e)) for s, e in T]
if os.environ.get("DUMPW"): json.dump(W, open(os.environ["DUMPW"], "w")); sys.exit(0)
print("first seg", segs[0]); print(f"{len(segs)} segments, {dur:.1f}s -> {TOTAL:.1f}s")

# ---------- 3. caption chunks (from edit sheet) ----------
# each: (number of script words, display text, style)  style: 1 small, 2 big caps, 3 italic accent, 32 = accent over big
CH = [
 (11,"",-1),(5,"think about|LAST YEAR'S GIFTS",32),(3,"how many are",1),(4,"STILL BEING PLAYED WITH?",2),(3,"most toys are",1),(3,"FORGOTTEN BY FEBRUARY",2),
 (5,"but some gifts change how",1),(5,"A KID SEES THE WORLD",2),(3,"like the moment",1),(3,"a 10-year-old|REALIZES",32),(6,"I can|MAKE MY OWN MONEY",32),
 (3,"it starts small",1),(3,"A LEMONADE STAND",2),(2,"in spring",1),(4,"WASHING A NEIGHBOR'S CAR",2),(4,"selling something|THEY MADE",32),
 (4,"THEY SET THE PRICE",2),(5,"talk to a|REAL CUSTOMER",32),(3,"COUNT EVERY DOLLAR",2),(3,"that comes in",1),
 (3,"and something clicks",1),(7,"that no toy could|EVER GIVE THEM",32),(1,"CONFIDENCE.",2),(1,"INDEPENDENCE.",2),(3,"the feeling of...",1),(4,"I DID THIS MYSELF",2),
 (4,"that feeling doesn't get",1),(4,"LOST UNDER THE BED",2),(5,"it grows up|WITH THEM",32),(4,"INTO THEIR FIRST JOB",2),(3,"THEIR FIRST BUSINESS",2),
 (7,"the family they'll|PROVIDE FOR ONE DAY",32),(4,"this Christmas, give them",1),(3,"SOMETHING THAT LASTS",2),
 (5,"THE ULTIMATE|KIDS ENTREPRENEUR WORKBOOK",32),(4,"business ideas, fair prices",1),(5,"customers, and|EVERY DOLLAR TRACKED",32),(3,"LINK IN BIO",2),
]
CH = [c for c in CH if c[0] > 0]
assert sum(c[0] for c in CH) == len(stoks), (sum(c[0] for c in CH), len(stoks))

# ---------- 4. B-roll plan: (card, first script word idx, last word idx, extra tail s) ----------
def find(seq, start=0):
    seq = [norm(x) for x in seq.split()]
    for i in range(start, len(sn)):
        if sn[i:i + len(seq)] == seq: return i
    raise ValueError(seq)
iGift = find("think about last year's"); iMany = find("how many are still"); iOwn = find("i can make my own money")
iLem = find("a lemonade stand in spring"); iCar = find("washing a neighbor's car"); iMade = find("selling something they made")
iPrice = find("they set the price"); iCnt = find("count every dollar that"); iJob = find("into their first job")
iBiz = find("their first business"); iFam = find("the family they'll provide"); iXmas = find("this christmas give them")
iBook = find("the ultimate kids entrepreneur"); iIdeas = find("business ideas fair prices")
BROLL = [
 ("gifts",   iGift,  iGift + 4,  0.0),   # Pexels 35182425 tree with a pile of wrapped gifts
 ("played",  iMany,  iMany + 12, 0.0),   # Pexels 3678297 girl leaves her toys (through "February")
 ("money",   iOwn,   iOwn + 5,   0.0),   # Pexels 6266251 hands counting bills
 ("lemon",   iLem,   iLem + 4,   0.0),   # Pexels 8541074 "Fresh homemade lemonade" sign
 ("car",     iCar,   iCar + 3,   0.0),   # Pexels 4863282 hand washing a car (landscape, centre crop)
 ("made",    iMade,  iMade + 3,  0.0),   # Pexels 7003268 boy holding a tray he decorated
 ("price",   iPrice, iPrice + 8, 0.0),   # Pexels 6590509 $20 bills
 ("count",   iCnt,   iCnt + 5,   0.0),   # Pexels 7735919 hands counting dollars
 ("job",     iJob,   iJob + 3,   0.0),   # Pexels 6201679 flipping a shop sign to OPEN
 ("biz",     iBiz,   iBiz + 2,   0.0),   # Pexels 7288127 young owner packing an order
 ("family",  iFam,   iFam + 6,   0.0),   # Pexels 6951066 mother and daughter on the couch
 ("xmas",    iXmas,  iXmas + 6,  0.0),   # Pexels 6098990 wrapping a present
 ("cover",   iBook,  iBook + 4,  0.0),   # Drive Clip 15 cover on white table
 ("pages",   iIdeas, iIdeas + 8, 0.0),   # Drive Clip 17 business ideas flip-through
]
bwin = []
for name, a, b, tail in BROLL:
    t0 = W[a][0]; t1 = (W[b + 1][0] if b + 1 < len(W) else W[b][1]) + tail
    bwin.append((name, t0, t1))
# a card tail that runs <0.4 s into the next caption chunk would leave that caption at
# card height over the presenter's face -> end the card exactly where that chunk starts
_cs = []; _wi = 0
for n_, _, _ in CH: _cs.append(W[_wi][0]); _wi += n_
for k, (name, t0, t1) in enumerate(bwin):
    hit = [c for c in _cs if t1 - 0.4 < c < t1 and c > t0 + 0.3]
    if hit: bwin[k] = (name, t0, min(hit))
print('broll', [(n, round(t1-t0,2)) for n,t0,t1 in bwin])
for n_, t0_, t1_ in bwin:
    cd_ = float(subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",f"{D}/cards/{n_}.mp4"],capture_output=True,text=True).stdout)
    assert cd_ >= t1_ - t0_, f"card {n_} is {cd_:.2f}s but its window is {t1_-t0_:.2f}s"
in_broll = lambda t: any(t0 <= t < t1 for _, t0, t1 in bwin)

# ---------- 5. ASS ----------
CAPY = int(os.environ.get("CAPY", "1130"))
CARDY = int(os.environ.get("CARDY", "640"))  # caption row while a card shows; 330 = above the card (for workbook pages with printed headings)  # talking-head caption row (y centre)
# caption colour, ASS &HAABBGGRR: yellow #F7D620 (Money Grandpa) by default; CAPCOL=white for the Money Auntie
YEL = {"yellow": "&H0020D6F7", "white": "&H00FFFFFF"}.get(os.environ.get("CAPCOL", "yellow"), os.environ.get("CAPCOL", "&H0020D6F7"))
hdr = f"""[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 0

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: T1,Oswald SemiBold,74,{YEL},{YEL},&H00000000,&H80000000,0,0,0,0,100,100,0,0,1,4,2,5,60,60,0,1
Style: T2,Oswald,118,{YEL},{YEL},&H00000000,&H80000000,1,0,0,0,100,100,1,0,1,5,3,5,60,60,0,1
Style: T3,Playfair Display,112,{YEL},{YEL},&H00000000,&H80000000,0,1,0,0,100,100,0,0,1,5,3,5,60,60,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
def ts(t):
    t = max(0, t); h = int(t // 3600); m_ = int(t % 3600 // 60); s = t % 60
    return f"{h}:{m_:02d}:{s:05.2f}"
def styled(words, style):
    """words: list of display words; returns ASS text"""
    if style == 1: return " ".join(words)
    if style == 2: return " ".join(words)
    if style == 3: return "{\\fnPlayfair Display\\b0\\i1}" + " ".join(words)
from PIL import ImageFont
# libass \\fs is line height, not em size: rendered width = PIL width * factor (measured)
_FN = {1: ("Oswald-600.ttf", 86, 0.60), 2: ("Oswald-700.ttf", 118, 0.60), 3: ("PlayfairDisplay-Italic.ttf", 112, 0.72)}
SAFE_W = 840   # px; keeps text clear of TikTok's right-hand icon rail (~x 960+)
def est_w(words, st, cta=False):
    fn, fs, k = _FN[st]
    if cta and st in (2, 3): fs = 84
    return ImageFont.truetype(f"{FONTS}/{fn}", fs).getlength(" ".join(words)) * k + 10
def fit_lines(lines, cta=False):
    out = []
    for ws, st in lines:
        if len(ws) > 1 and est_w(ws, st, cta) > SAFE_W:
            cut = min(range(1, len(ws)), key=lambda i: max(est_w(ws[:i], st, cta), est_w(ws[i:], st, cta)))
            out += [(ws[:cut], st), (ws[cut:], st)]
        else:
            out.append((ws, st))
    return out
ev = []
wi = 0
chunks = []
for n, disp, style in CH:
    a, b = wi, wi + n - 1; wi += n
    chunks.append((a, b, disp, style))
for ci, (a, b, disp, style) in enumerate(chunks):
    if style == -1: continue
    end = W[chunks[ci + 1][0]][0] if ci + 1 < len(chunks) else W[b][1] + 0.6
    if ci + 1 < len(chunks) and chunks[ci + 1][3] == -1:
        end = W[chunks[ci + 1][1]][1] + 0.3  # hold CTA title over the blank chunk
    if end - W[a][0] < 0.25: end = W[a][0] + 0.25
    # display words (split on | for stacked); reveal word-by-word over the chunk's script-word times
    if style == 32:
        top, bot = disp.split("|"); lines = [(top.split(), 3), (bot.split(), 2)]
    else:
        lines = [(disp.split(), style)]
    cta = 'WORKBOOK' in disp
    lines = fit_lines(lines, cta)
    dwords = [(w, li) for li, (ws, _) in enumerate(lines) for w in ws]
    nd = len(dwords)
    # map display-word k to a script-word time
    times = [W[a + min(n - 1, round(k * (b - a) / max(nd - 1, 1)))][0] for k in range(nd)] if nd else []
    if nd and (b - a + 1) != nd:
        times = [W[a][0] + (W[b][0] - W[a][0]) * k / max(nd - 1, 1) for k in range(nd)]
    ypos = CARDY if in_broll(W[a][0] + 0.05) else CAPY
    cta = 'WORKBOOK' in disp
    if cta: ypos = 300
    for k in range(nd):
        t0 = times[k]; t1 = times[k + 1] if k + 1 < nd else end
        if t1 - t0 < 0.04: continue
        shown = dwords[:k + 1]
        parts = []
        for li, (ws, st) in enumerate(lines):
            vis = [w for w, l in shown if l == li]
            if not vis: continue
            stn = {1: "T1", 2: "T2", 3: "T3"}[st]
            txt = " ".join(vis)
            tag = {"T1": "{\\fnOswald SemiBold\\b0\\i0\\fs86}", "T2": "{\\fnOswald\\b1\\i0\\fs%d}" % (84 if cta else 118), "T3": "{\\fnPlayfair Display\\b0\\i1\\fs%d}" % (84 if cta else 112)}[stn]
            parts.append(tag + txt)
        base = {1: "T1", 2: "T2", 3: "T3", 32: "T2"}[style]
        edges = sorted({t0, t1} | {e for _, w0, w1 in bwin for e in (w0, w1) if t0 < e < t1})
        for u0, u1 in zip(edges, edges[1:]):
            y = 300 if cta else (CARDY if in_broll((u0 + u1) / 2) else CAPY)
            if u1 - u0 < 0.3 and len(edges) > 2: print(f"WARN caption piece {u0:.2f}-{u1:.2f}s flips position: {disp}")
            ev.append(f"Dialogue: 0,{ts(u0)},{ts(u1)},{base},,0,0,0,,{{\\pos(540,{y})}}" + "\\N".join(parts))
_he = ts(W[11][0])
ev = [f"Dialogue: 0,0:00:00.00,{_he},T2,,0,0,0,,{{\\pos(540,1130)}}{{\\fnOswald\\b1\\i0\\fs118}}YOUR KID DOESN'T NEED",
      f"Dialogue: 0,0:00:00.00,{_he},T2,,0,0,0,,{{\\pos(540,1265)}}{{\\fnOswald\\b1\\i0\\fs118}}MORE TOYS",
      f"Dialogue: 0,0:00:00.00,{_he},T2,,0,0,0,,{{\\pos(540,1400)}}{{\\fnOswald\\b1\\i0\\fs118}}THIS CHRISTMAS.",
      f"Dialogue: 0,0:00:00.00,{_he},T3,,0,0,0,,{{\\pos(540,1530)}}{{\\fnPlayfair Display\\b0\\i1\\fs104}}they need this"] + ev
open(f"{D}/caps.ass", "w").write(hdr + "\n".join(ev) + "\n")

# ---------- 6. ffmpeg graph ----------
# WHIP="0.24,0.20,1.40,200": open on the wide shot, zoom-blur to 1.4x (top row 200) from 0.24 s over 0.20 s, + whoosh
WHIP = [float(x) for x in os.environ["WHIP"].split(",")] if os.environ.get("WHIP") else None
fc = []
for i, (s, e) in enumerate(segs):
    z = i % 2 == 1  # alternate punch-in on every other cut
    v = f"[0:v]trim={s:.3f}:{e:.3f},setpts=PTS-STARTPTS"
    if z: v += ",scale=1210:-2,crop=1080:1920:65:60"
    if i == 0 and WHIP:
        # reference-style open: wide shot, then a fast zoom-blur push-in to a medium shot (WHIP = tw,dw,Z,top)
        # zoompan keeps a fixed 1080x1920 output (scale+crop with eval=frame drifts off-centre: crop never re-reads
        # in_w); running at 125 fps and tmix-ing 5 sub-frames gives real zoom motion blur, not ghosted double images.
        tw, dw, Zm, top = WHIP; R = 125
        P = f"clip((in/{R}-{tw})/{dw}\\,0\\,1)"
        zp = f"x='(iw-iw/zoom)/2':y='(zoom-1)/({Zm}-1)*{top}':d=1:s=1080x1920"
        fc.append(v + ",fps=25,split[w0a][w0b]")
        fc.append(f"[w0a]fps={R},zoompan=z='1+({Zm}-1)*({P}*{P}*(3-2*{P}))':{zp}:fps={R},tmix=frames=5,fps=25,setsar=1,format=yuv420p[w0bl]")
        fc.append(f"[w0b]zoompan=z='if(lt(in/25\\,{tw+dw}),1,{Zm})':{zp}:fps=25,setsar=1,format=yuv420p[w0sh]")
        fc.append(f"[w0sh][w0bl]overlay=enable='between(t,{tw},{tw+dw})',setsar=1,fps=25,format=yuv420p[v{i}]")
    else:
        fc.append(v + f",setsar=1,fps=25,format=yuv420p[v{i}]")
    fc.append(f"[0:a]atrim={s:.3f}:{e:.3f},asetpts=PTS-STARTPTS,afade=t=in:d=0.01,afade=t=out:st={max(0,e-s-0.015):.3f}:d=0.015[a{i}]")
fc.append("".join(f"[v{i}][a{i}]" for i in range(len(segs))) + f"concat=n={len(segs)}:v=1:a=1[vb][ab]")
inputs = ["-i", AV]
last = "vb"
for j, (name, t0, t1) in enumerate(bwin):
    inputs += ["-itsoffset", f"{t0:.3f}", "-i", f"{D}/cards/{name}.mp4"]
    fc.append(f"[{last}][{j+1}:v]overlay=0:0:enable='between(t,{t0:.3f},{t1:.3f})':eof_action=pass[o{j}]")
    last = f"o{j}"
fc.append(f"[{last}]ass={D}/caps.ass:fontsdir={FONTS}[vout]")
# SFX: register on "first sale", clink on "counting every dollar", soft beep on "grab"
sfx = [(f"{SFXDIR}/clink.mp3", W[iCnt][0], 0.45), (f"{SFXDIR}/register.mp3", W[iBiz][0], 0.35), (f"{SFXDIR}/beep.mp3", W[iBook][0], 0.3)]
if WHIP: sfx.append((f"{SFXDIR}/whoosh.mp3", max(0.0, WHIP[0] + WHIP[1] / 2 - 0.11), 0.4))  # whoosh peak at mid-zoom
k0 = len(inputs) // 2 if False else None
n_in = 1 + len(bwin)
mix = ["[ab]highpass=f=70,acompressor=threshold=-20dB:ratio=2.5:attack=8:release=120,aresample=48000[voice]"]
labels = ["[voice]"]
for j, (path, t, vol) in enumerate(sfx):
    inputs += ["-i", path]
    mix.append(f"[{n_in + j}:a]aresample=48000,volume={vol},adelay={int(t*1000)}|{int(t*1000)}[s{j}]")
    labels.append(f"[s{j}]")
# faint room tone so pauses never drop to digital silence
mix.append(f"anoisesrc=color=brown:amplitude=0.0025:sample_rate=48000:d={TOTAL:.2f}[rt]")
labels.append("[rt]")
mix.append("".join(labels) + f"amix=inputs={len(labels)}:normalize=0:duration=first,loudnorm=I=-14:TP=-1.5:LRA=9,aresample=48000[aout]")
fc += mix
cmd = ["ffmpeg", "-v", "error", "-y"] + inputs + ["-filter_complex", ";".join(fc), "-map", "[vout]", "-map", "[aout]",
       "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-pix_fmt", "yuv420p", "-r", "25",
       "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", OUT]
open(f"{D}/cmd.txt", "w").write(" ".join(cmd))
r = subprocess.run(cmd)
print("ffmpeg exit", r.returncode, "->", OUT, f"{TOTAL:.1f}s")
