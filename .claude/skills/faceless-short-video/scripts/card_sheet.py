import sys,subprocess,glob,os
from PIL import Image,ImageDraw,ImageFont
d=sys.argv[1]; out=sys.argv[2]; tiles=[]
for f in sorted(glob.glob(f"{d}/cards/*.mp4")):
    du=float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",f]))
    row=[]
    for t in [0.0, du/2, du-0.1]:
        o="/tmp/claude-0/s/263737003962/scratchpad/_cf_"+os.path.basename(d)+".jpg"
        subprocess.run(["ffmpeg","-v","error","-y","-ss",f"{t:.2f}","-i",f,"-frames:v","1","-vf","crop=875:1094:102:413,scale=175:219",o])
        row.append(Image.open(o).copy())
    im=Image.new("RGB",(3*177,245),"black");dr=ImageDraw.Draw(im)
    for k,r in enumerate(row): im.paste(r,(k*177,24))
    dr.text((4,2),f"{os.path.basename(f)} {du:.1f}s",fill="yellow",font=ImageFont.load_default(size=18)); tiles.append(im)
c=4; W,H=tiles[0].size
s=Image.new("RGB",(c*W+c*6,((len(tiles)+c-1)//c)*(H+6)),"gray")
for n,t in enumerate(tiles): s.paste(t,((n%c)*(W+6),(n//c)*(H+6)))
s.save(out,quality=85)
