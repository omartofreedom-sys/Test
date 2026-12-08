import sys, time, json, os
from faster_whisper import WhisperModel
t=time.time()
m=WhisperModel("base.en", device="cpu", compute_type="int8", download_root=os.environ.get("WHISPER_DIR", os.path.expanduser("~/.cache/whisper-models")))
print("model loaded in %.1fs"%(time.time()-t), flush=True)
import subprocess, numpy as np
audio=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",sys.argv[1],"-ac","1","-ar","16000","-f","s16le","-"],capture_output=True).stdout,np.int16).astype(np.float32)/32768
segs,_=m.transcribe(audio, word_timestamps=True, vad_filter=False)
words=[]
for s in segs:
    for w in s.words: words.append({"w":w.word.strip(),"s":round(w.start,2),"e":round(w.end,2)})
json.dump(words,open(sys.argv[2],"w"))
print("words:",len(words),"time %.1fs"%(time.time()-t))
print(" ".join(f"{x['w']}[{x['s']}]" for x in words[:30]))
