"""2D page-turn segment for the Ep 4 build: turns the right page of image A over the spiral to reveal image B."""
import math, os, numpy as np, cv2
from PIL import Image, ImageFilter

def still_frame(path, z, focus, W=1080, H=1920):
    im = Image.open(path).convert('RGB')
    s0 = max(W / im.width, H / im.height)
    bw, bh = im.width * s0 * z, im.height * s0 * z
    big = im.resize((round(bw), round(bh)), Image.LANCZOS)
    x0 = min(max(focus[0] * bw - W / 2, 0), bw - W); y0 = min(max(focus[1] * bh - H / 2, 0), bh - H)
    fr = big.crop((round(x0), round(y0), round(x0) + W, round(y0) + H))
    def to_out(u, v):
        return (u * bw - round(x0), v * bh - round(y0))
    return np.array(fr), to_out

def render_flip(a, b, poly, z, focus, dur, t0, turn, outdir, fps=30):
    A, f = still_frame(a, z, focus); B, _ = still_frame(b, z, focus)
    H, W = A.shape[:2]
    S1, R1, R2, S2 = [np.array(f(*p), np.float32) for p in poly]  # spine top, right top, right bottom, spine bottom
    src = np.float32([S1, R1, R2, S2])
    # texture of the page front (from A) and its back (blank, faint show-through of the front)
    M0 = cv2.getPerspectiveTransform(src, np.float32([[0, 0], [800, 0], [800, 1000], [0, 1000]]))
    front = cv2.warpPerspective(A, M0, (800, 1000))
    back = cv2.GaussianBlur(cv2.flip(front, 1), (0, 0), 9)
    paper = np.full_like(back, 236)
    back = (paper * 0.82 + back * 0.18).astype(np.uint8)
    # hand mask from B (skin in the lower right)
    hsv = cv2.cvtColor(B, cv2.COLOR_RGB2HSV)
    skin = ((hsv[..., 0] < 25) & (hsv[..., 1] > 40) & (hsv[..., 2] > 90)).astype(np.uint8) * 255
    yy, xx = np.mgrid[0:H, 0:W]
    skin[(xx < W * 0.55) | (yy < H * 0.55)] = 0
    same = (np.abs(A.astype(np.int16) - B.astype(np.int16)).max(axis=2) < 30).astype(np.uint8) * 255
    same = cv2.erode(same, np.ones((5, 5), np.uint8))
    skin = cv2.bitwise_and(skin, same)
    skin = cv2.morphologyEx(skin, cv2.MORPH_CLOSE, np.ones((25, 25), np.uint8))
    skin = cv2.GaussianBlur(skin, (0, 0), 3).astype(np.float32)[..., None] / 255
    os.makedirs(outdir, exist_ok=True)
    n = round(dur * fps)
    for i in range(n):
        t = i / fps
        p = min(max((t - t0) / turn, 0), 1)
        p = 0.5 - 0.5 * math.cos(math.pi * p)  # ease in-out
        if p <= 0:
            fr = A.copy()
        elif p >= 1:
            fr = B.copy()
        else:
            c, sn = math.cos(math.pi * p), math.sin(math.pi * p)
            def move(R, S):
                d = R - S
                return np.float32([S[0] + d[0] * c, S[1] + d[1] * (1 + 0.12 * sn) - 70 * sn])
            Q = np.float32([S1, move(R1, S1), move(R2, S2), S2])
            tex = front if c > 0 else back
            if c <= 0:  # page is past vertical: its edge now lies left of the spine, texture mirrored already
                pass
            dst = np.float32([[0, 0], [800, 0], [800, 1000], [0, 1000]])
            M = cv2.getPerspectiveTransform(dst, Q)
            shade = 1 - 0.38 * sn if c > 0 else 0.78 + 0.22 * (1 - sn)
            warped = cv2.warpPerspective((tex * shade).clip(0, 255).astype(np.uint8), M, (W, H))
            mask = cv2.warpPerspective(np.full((1000, 800), 255, np.uint8), M, (W, H)).astype(np.float32)[..., None] / 255
            under = B.astype(np.float32)
            # soft shadow cast by the lifted page onto the next page, near the spine
            sh = cv2.GaussianBlur(mask[..., 0], (0, 0), 25)[..., None]
            under = under * (1 - 0.35 * sn * sh)
            fr = under * (1 - mask) + warped.astype(np.float32) * mask
            fr = fr * (1 - skin) + B.astype(np.float32) * skin  # keep the hand on top
            fr = fr.clip(0, 255).astype(np.uint8)
        Image.fromarray(fr).save(os.path.join(outdir, f'{i:04d}.jpg'), quality=93)
    return n
