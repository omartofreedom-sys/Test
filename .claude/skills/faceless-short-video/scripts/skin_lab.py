"""Measure presenter skin tone in CIE Lab (catches looks that render too red).

usage: python3 skin_lab.py <video> <time_s> <crop w:h:x:y> [ffmpeg_filter]
Pick a crop on a cheek/forehead patch (no beard, glasses or shadow). The
optional filter is applied before the crop, to preview a correction, e.g.
"selectivecolor=reds=0 -0.12 -0.10 0". Target for KWW presenters: a* ~16-19,
hue (atan2 b*,a*) ~43-44 deg. Manor Grandpa raw read a* 22.5 / hue 40 (too red).
"""
import sys, subprocess, tempfile, os
import numpy as np
from PIL import Image

def lab(img):
    a = np.asarray(img.convert('RGB')).astype(float) / 255
    a = np.where(a > 0.04045, ((a + 0.055) / 1.055) ** 2.4, a / 12.92)
    M = np.array([[0.4124, 0.3576, 0.1805], [0.2126, 0.7152, 0.0722], [0.0193, 0.1192, 0.9505]])
    xyz = a @ M.T / np.array([0.9505, 1, 1.089])
    f = np.where(xyz > 0.008856, np.cbrt(xyz), 7.787 * xyz + 16 / 116)
    return np.stack([116 * f[..., 1] - 16, 500 * (f[..., 0] - f[..., 1]), 200 * (f[..., 1] - f[..., 2])], -1)

video, t, crop = sys.argv[1], sys.argv[2], sys.argv[3]
flt = (sys.argv[4] + ',' if len(sys.argv) > 4 else '') + f'crop={crop}'
out = os.path.join(tempfile.mkdtemp(), 'sk.png')
subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-ss', t, '-i', video,
                '-frames:v', '1', '-vf', flt, out], check=True)
L = lab(Image.open(out)).reshape(-1, 3).mean(0)
print('L %.1f a* %.1f b* %.1f hue %.1f deg' % (*L, np.degrees(np.arctan2(L[2], L[1]))))
