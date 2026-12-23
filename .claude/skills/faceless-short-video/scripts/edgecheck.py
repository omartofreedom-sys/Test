"""edgecheck.py <workdir> [video] [offset_s]: compare, frame by frame, when a card is really on screen (black left margin)
with the card windows in cmd.txt / wins.txt. Any mismatch is a one-frame flash or a caption in the wrong place."""
import sys,re,subprocess,json,os,numpy as np
d=sys.argv[1]; v=sys.argv[2] if len(sys.argv)>2 else f"{d}/final.mp4"; off=float(sys.argv[3]) if len(sys.argv)>3 else 0
if os.path.exists(f"{d}/bwin.json"): win=[tuple(x[1:]) for x in json.load(open(f"{d}/bwin.json"))]
else: win=[tuple(map(float,m)) for m in re.findall(r"between\(t,([\d.]+),([\d.]+)\)':eof_action",open(f"{d}/cmd.txt").read())]
W,H=20,160
r=subprocess.run(["ffmpeg","-nostdin","-v","error","-i",v,"-vf",f"crop=80:1000:0:460,scale={W}:{H}","-f","rawvideo","-pix_fmt","gray","-"],capture_output=True).stdout
a=np.frombuffer(r,np.uint8).reshape(-1,H*W).mean(1); card=a<20
n0=round(off*25); bad=[]
for i in range(n0,len(a)):
    t=(i-n0)/25; e=any(x<=t<y for x,y in win)
    if e!=bool(card[i]): bad.append((i,round(i/25,2),'card stays' if card[i] else 'card missing'))
print(d,'frames',len(a),'cards',len(win),'mismatches',len(bad),bad[:30])
