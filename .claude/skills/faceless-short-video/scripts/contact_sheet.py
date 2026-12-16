import sys,subprocess,os
from PIL import Image,ImageDraw,ImageFont
d=sys.argv[1]; out=sys.argv[2]; ids=sys.argv[3:]
rows=[]
for i in ids:
    f=f"{d}/{i}.mp4"
    dur=float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",f]).strip())
    ims=[]
    for k,p in enumerate([.1,.35,.6,.85]):
        t=dur*p; o=f"/tmp/claude-0/s/263737003962/scratchpad/_cs{k}.jpg"
        subprocess.run(["ffmpeg","-v","error","-y","-ss",f"{t:.2f}","-i",f,"-frames:v","1","-vf","scale=180:320:force_original_aspect_ratio=decrease,pad=180:320:(ow-iw)/2:(oh-ih)/2",o])
        ims.append((Image.open(o).copy(),t))
    row=Image.new("RGB",(4*184+10,350),"black"); dr=ImageDraw.Draw(row)
    for k,(im,t) in enumerate(ims):
        row.paste(im,(k*184,28)); dr.text((k*184+4,330),f"@{t:.1f}",fill="yellow")
    dr.text((4,4),i,fill="white",font=ImageFont.load_default(size=20))
    rows.append(row)
cols=3; W=rows[0].width; H=rows[0].height
sheet=Image.new("RGB",(cols*W,((len(rows)+cols-1)//cols)*H),"gray")
for n,r in enumerate(rows): sheet.paste(r,((n%cols)*W,(n//cols)*H))
sheet.save(out,quality=85)
