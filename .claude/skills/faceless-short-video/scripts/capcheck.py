"""Frame-by-frame QA after a build: flags any frame where a caption sits at card height (top band) with no card
showing (= caption over the presenter's face), and any card that shows for a single frame (flicker).
usage: python3 capcheck.py final.mp4 [yellow|white]   (white captions can false-alarm on bright scenery)"""
import sys,subprocess,numpy as np
src=sys.argv[1]; col=sys.argv[2] if len(sys.argv)>2 else 'yellow'
W,H=270,480
p=subprocess.run(['ffmpeg','-nostdin','-v','error','-i',src,'-vf',f'scale={W}:{H}','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
f=np.frombuffer(p,np.uint8).reshape(-1,H,W,3).astype(np.int16)
n=len(f); bad=[]
side=f[:,125:375,0:22].mean(axis=(1,2,3))   # left margin beside a card (black when a card shows)
card=side<12
r,g,b=f[...,0],f[...,1],f[...,2]
if col=='yellow': m=(r>200)&(g>170)&(b<90)
else: m=(r>225)&(g>225)&(b>225)
top=m[:,38:103,40:230].sum(axis=(1,2))  # caption band around y 150-410 (full res)
for i in range(n):
    if top[i]>150 and not card[i]: bad.append(i)
flick=[i for i in range(1,n-1) if card[i]!=card[i-1] and card[i]!=card[i+1]]
print(src,'frames',n,'card frames',int(card.sum()),'top-caption-without-card',[(i,round(i/25,2)) for i in bad][:20],'one-frame flicker',flick)
