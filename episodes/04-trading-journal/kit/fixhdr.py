#!/usr/bin/env python3
"""Replace a morphing handwritten header in a Flow clip with the clean header from the clip's last frame.
usage: fixhdr.py in.mp4 out.mp4 t0 x0 y0 x1 y1  (patch box in frame pixels; applied from t0 to the end)"""
import sys, subprocess, numpy as np, cv2

src, dst, t0 = sys.argv[1], sys.argv[2], float(sys.argv[3])
x0, y0, x1, y1 = map(int, sys.argv[4:8])
cap = cv2.VideoCapture(src)
fps = cap.get(cv2.CAP_PROP_FPS); n = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
W = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH)); H = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
frames = []
while True:
    ok, f = cap.read()
    if not ok: break
    frames.append(f)
ref = frames[-1]
patch = ref[y0:y1, x0:x1].astype(np.float32)
mask = np.zeros((y1 - y0, x1 - x0), np.float32)
m = 18
mask[m:-m, m:-m] = 1
mask = cv2.GaussianBlur(mask, (0, 0), 8)[..., None]
# tracking window around the header (page top + spiral), away from the hand
tx0, ty0, tx1, ty1 = max(x0 - 220, 0), max(y0 - 120, 0), min(x1 + 300, W), min(y1 + 160, H)
rg = cv2.cvtColor(ref[ty0:ty1, tx0:tx1], cv2.COLOR_BGR2GRAY).astype(np.float32)
win = cv2.createHanningWindow(rg.shape[::-1], cv2.CV_32F)
out = cv2.VideoWriter('/tmp/_fixhdr.mp4', cv2.VideoWriter_fourcc(*'mp4v'), fps, (W, H))
start = int(round(t0 * fps))
for i, f in enumerate(frames):
    if i >= start:
        g = cv2.cvtColor(f[ty0:ty1, tx0:tx1], cv2.COLOR_BGR2GRAY).astype(np.float32)
        (dx, dy), _ = cv2.phaseCorrelate(rg, g, win)
        M = np.float32([[1, 0, dx], [0, 1, dy]])
        shifted = cv2.warpAffine(ref, M, (W, H), borderMode=cv2.BORDER_REPLICATE)[y0:y1, x0:x1].astype(np.float32)
        a = min(1.0, (i - start + 1) / 4)
        roi = f[y0:y1, x0:x1].astype(np.float32)
        f = f.copy()
        f[y0:y1, x0:x1] = (roi * (1 - mask * a) + shifted * mask * a).clip(0, 255).astype(np.uint8)
    out.write(f)
out.release()
subprocess.run(f'ffmpeg -v error -y -i /tmp/_fixhdr.mp4 -i {src} -map 0:v -map 1:a? -c:v libx264 -preset medium -crf 16 -pix_fmt yuv420p -c:a copy {dst}', shell=True, check=True)
print('ok', dst, n, 'frames', 'patched from', start)
