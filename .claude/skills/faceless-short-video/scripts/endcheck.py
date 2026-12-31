# Run from the folder that holds the per-video folders: endcheck.py <video folder>...
# endchk.py : last 30 frames of each master, C = card on black, P = presenter; a lone P after C is a flash
import cv2,sys
for p in sys.argv[1:]:
    c=cv2.VideoCapture(p+'/master.mp4'); n=int(c.get(7)); r=''
    for k in range(n-30,n):
        c.set(1,k); ok,f=c.read(); r+='?' if not ok else ('C' if f[1650:1900,20:1060].mean()<6 else 'P')
    print(p,n,r,'OK' if len(set(r))==1 else 'CHECK')
