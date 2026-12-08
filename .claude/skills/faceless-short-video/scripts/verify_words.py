import sys,subprocess,os,numpy as np
from faster_whisper import WhisperModel
m=WhisperModel(sys.argv[4], device="cpu", compute_type="int8", download_root=os.environ.get("WHISPER_DIR", os.path.expanduser("~/.cache/whisper-models")))
a=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-ss",sys.argv[2],"-t",sys.argv[3],"-i",sys.argv[1],"-ac","1","-ar","16000","-f","s16le","-"],capture_output=True).stdout,np.int16).astype(np.float32)/32768
for s in m.transcribe(a, beam_size=5)[0]: print(repr(s.text))
