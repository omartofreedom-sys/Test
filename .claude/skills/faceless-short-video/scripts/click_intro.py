"""'Click-click-click' cold open: N full-screen snapshot stills, each with a camera-shutter click and a white flash,
prepended before the presenter's first word (user request, Dec 2026: "beginning hook starts with click click click
... sound like a keyboard or shutter").
usage: python3 click_intro.py out.mp4 --sfx shutter_one.mp3 --each 0.3 \
         --shots pex/36108516.mp4@3.0 pex/5976671.mp4@4.0 pex2/12893607.mp4@2.5 [--crop "scale=..."]
  each shot = <video or image>@<timestamp s>; the frame is scaled to fill 1080x1920 (centre crop).
Output: 1080x1920, 25 fps, 48 kHz stereo AAC, so it concatenates with build.py's output:
  ffmpeg -i intro.mp4 -i final.mp4 -filter_complex "[0:v][0:a][1:v][1:a]concat=n=2:v=1:a=1[v][a]" -map "[v]" -map "[a]" ...
Make the single-click SFX first, e.g. cut the loudest click from HeyGen SFX "Camera Burst" (id 618e3c54f29b2c13):
  ffmpeg -i shutter_burst.mp3 -ss 0.40 -t 0.20 -af afade=t=out:st=0.15:d=0.05 shutter_one.wav"""
import argparse, subprocess, os, tempfile
a = argparse.ArgumentParser(); a.add_argument("out"); a.add_argument("--sfx", required=True)
a.add_argument("--each", type=float, default=0.3); a.add_argument("--shots", nargs="+", required=True)
a.add_argument("--gain", type=float, default=-3.0, help="click level, dB")
o = a.parse_args(); tmp = tempfile.mkdtemp()
fill = "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1"
ins, fc = [], []
for i, s in enumerate(o.shots):
    src, ts = s.rsplit("@", 1); png = f"{tmp}/s{i}.png"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", ts, "-i", src, "-frames:v", "1", "-vf", fill, png], check=True)
    ins += ["-loop", "1", "-t", f"{o.each}", "-i", png]
    # slight push-in + white flash that fades out over 0.12 s
    fc.append(f"[{i}:v]scale=w='trunc(1100*(1+0.04*t/{o.each})/2)*2':h=-2:eval=frame,crop=1080:1920,fps=25,"
              f"format=yuv420p,setsar=1" + (",fade=t=in:st=0:d=0.12:color=white" if i else "") + f"[v{i}]")
n = len(o.shots); dur = n * o.each
ins += ["-i", o.sfx]
delays = "|".join(str(int(i * o.each * 1000)) for i in range(n))
fc.append("".join(f"[v{i}]" for i in range(n)) + f"concat=n={n}:v=1:a=0[v]")
fc.append(f"[{n}:a]aformat=sample_rates=48000:channel_layouts=stereo,volume={o.gain}dB,asplit={n}" +
          "".join(f"[c{i}]" for i in range(n)))
for i in range(n): fc.append(f"[c{i}]adelay={int(i * o.each * 1000)}:all=1[d{i}]")
fc.append("".join(f"[d{i}]" for i in range(n)) + f"amix=inputs={n}:normalize=0:duration=longest,apad=pad_dur=1,atrim=end={dur}[a]")
subprocess.run(["ffmpeg", "-v", "error", "-y", *ins, "-filter_complex", ";".join(fc), "-map", "[v]", "-map", "[a]",
                "-c:v", "libx264", "-crf", "16", "-preset", "veryfast", "-r", "25", "-c:a", "aac", "-b:a", "192k",
                "-ar", "48000", "-t", f"{dur:.2f}", o.out], check=True)
print("intro:", o.out, f"{dur:.2f}s")
