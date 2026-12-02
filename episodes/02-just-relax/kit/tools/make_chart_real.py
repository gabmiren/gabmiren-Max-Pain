"""Realistic trading-platform chart for the Max Pain "Just relax" episode.

Draws a generic dark futures platform (no real brand) onto the blank monitor of
stills/still4_blank_monitor.jpg and renders the three monitor beats at 1080x1920, 24 fps:
  chart_a  2.8 s  price hovering just above the long entry, small green P&L
  chart_b  2.0 s  red candles press down onto the entry line, P&L fades to zero then red
  chart_c  1.3 s  one giant red candle falls off the bottom, P&L -$4,770, balance $230,
                  screen floods red and the frame shakes
Usage: python3 make_chart_real.py <episode_dir>   (writes source-clips/chart_*.mp4 there)
"""
import math, os, random, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

EP = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else ".")
STILL = os.path.join(EP, "stills", "still4_blank_monitor.jpg")
OUT = os.path.join(EP, "source-clips")
W, H, FPS = 1080, 1920, 24
INTER = "/usr/share/fonts/opentype/inter/Inter-{}.otf"
MONO = "/usr/share/fonts/truetype/google-fonts/ofl/roboto/RobotoMono[wght].ttf"
if not os.path.exists(MONO):
    MONO = INTER.format("Medium")


def font(w, size):
    return ImageFont.truetype(INTER.format(w), size)


def mono(size):
    f = ImageFont.truetype(MONO, size)
    try:
        f.set_variation_by_axes([500])
    except Exception:
        pass
    return f


# ---- frame and screen geometry (measured on still4: screen 85,851 -> 1363,1576 at 1438x2576) ----
src = Image.open(STILL).convert("RGB")
sw0, sh0 = src.size
crop_h = round(sw0 * 16 / 9)
top = (sh0 - crop_h) // 2
base = src.crop((0, top, sw0, top + crop_h)).resize((W, H), Image.LANCZOS)
k = W / sw0
SX0, SY0 = round(85 * k), round((851 - top) * k)
SX1, SY1 = round(1363 * k), round((1576 - top) * k)
SW, SH = SX1 - SX0, SY1 - SY0
S = 2                     # draw the UI at 2x, then downscale (soft, like a real panel)
ZU = 1.3                  # UI zoom: everything ~30% bigger so it reads on a phone
UW, UH = round(SW * S / ZU), round(SH * S / ZU)

# ---- palette (generic dark platform) ----
BG = (19, 23, 34)
GRID = (36, 41, 56)
TXT = (178, 184, 198)
DIM = (110, 117, 132)
UP = (38, 166, 154)
DN = (239, 83, 80)
POS = (41, 98, 255)
PANEL = (24, 28, 40)
LINE = (44, 49, 64)

# ---- price data: 1-minute NQ, long entry at 21,452.25, 12 MNQ ($24 per point) ----
ENTRY = 21452.25
PT_VAL = 24.0
BAL0 = 5000.00
random.seed(20261120)
hist = []
p = 21431.0
for i in range(58):
    drift = 0.38 if i < 44 else 0.12
    o = p
    c = o + random.gauss(drift, 1.6)
    hi = max(o, c) + abs(random.gauss(0, 0.9))
    lo = min(o, c) - abs(random.gauss(0, 0.9))
    v = abs(random.gauss(900, 320)) + 150
    hist.append([o, hi, lo, c, v])
    p = c
off = (ENTRY + 2.5) - hist[-1][3]          # last close a little above entry
hist = [[o + off, h + off, l + off, c + off, v] for o, h, l, c, v in hist]
TIMES = [f"10:{m:02d}" for m in range(0, 60, 10)]


def fmt(x):
    return f"{x:,.2f}"


def money(x):
    s = f"${abs(x):,.2f}"
    return ("+" if x >= 0 else "-") + s


# ---- layout inside the screen (2x units) ----
TB = 64              # top toolbar
ST = 46              # status bar at the bottom
AX = 150             # right price axis width
TA = 40              # time axis height
CX0, CY0 = 0, TB + 40
CX1, CY1 = UW - AX, UH - ST - TA
VOLH = 110           # volume band height inside the chart area


def ui(cands, last, lo=21420.0, hi=21470.0, flood=0.0, bal=None, pnl=None, alert=None):
    """Draw one platform frame. cands: list of [o,h,l,c,v]; last: current price."""
    im = Image.new("RGB", (UW, UH), BG)
    d = ImageDraw.Draw(im)
    # toolbar
    d.rectangle((0, 0, UW, TB), fill=PANEL)
    d.line((0, TB, UW, TB), fill=LINE, width=2)
    x = 22
    for wdt in (34, 34, 34):
        d.rounded_rectangle((x, 16, x + wdt, 48), 6, outline=(70, 76, 92), width=2)
        x += wdt + 14
    d.text((x + 10, 14), "NQ1!", font=font("SemiBold", 30), fill=(222, 226, 235))
    d.text((x + 100, 18), "E-mini Nasdaq-100 Futures · 1 · CME", font=font("Regular", 24), fill=DIM)
    for i, lab in enumerate(("1m", "5m", "15m", "1h", "D")):
        bx = UW - 560 + i * 74
        if i == 0:
            d.rounded_rectangle((bx - 10, 14, bx + 46, 50), 6, fill=(42, 48, 66))
        d.text((bx, 18), lab, font=font("Medium", 24), fill=(222, 226, 235) if i == 0 else DIM)
    d.rounded_rectangle((UW - 170, 12, UW - 22, 52), 8, fill=POS)
    d.text((UW - 148, 17), "Trade", font=font("SemiBold", 26), fill=(255, 255, 255))
    # OHLC readout row
    o, h_, l_, c, v = cands[-1]
    col = UP if c >= o else DN
    d.text((22, TB + 8), "O", font=font("Medium", 22), fill=DIM)
    rx = 44
    for lab, val in (("O", o), ("H", h_), ("L", l_), ("C", c)):
        if lab != "O":
            d.text((rx, TB + 8), lab, font=font("Medium", 22), fill=DIM)
            rx += 20
        d.text((rx, TB + 8), fmt(val), font=mono(22), fill=col)
        rx += 150
    chg = c - hist[-2][3]
    d.text((rx, TB + 8), f"{chg:+.2f} ({chg / c * 100:+.2f}%)", font=mono(22), fill=col)

    # grid + price axis
    def y(pr):
        return CY0 + (hi - pr) / (hi - lo) * (CY1 - VOLH - CY0)

    step = 5.0
    g = math.ceil(lo / step) * step
    while g <= hi:
        yy = y(g)
        if CY0 < yy < CY1 - VOLH:
            d.line((CX0, yy, CX1, yy), fill=GRID, width=1)
            d.text((CX1 + 14, yy - 13), fmt(g), font=mono(22), fill=DIM)
        g += step
    d.line((CX1, TB, CX1, UH - ST), fill=LINE, width=2)
    n_vis = 46
    cw = (CX1 - CX0 - 30) / n_vis
    for i, t in enumerate(TIMES):
        xx = CX0 + 40 + i * (CX1 - CX0 - 40) / len(TIMES)
        d.line((xx, CY0, xx, CY1), fill=GRID, width=1)
        d.text((xx - 26, CY1 + 8), t, font=mono(20), fill=DIM)
    d.line((0, CY1, UW, CY1), fill=LINE, width=2)

    # volume
    vis = cands[-n_vis:]
    vmax = max(cv[4] for cv in vis)
    for i, (o, h_, l_, c, v) in enumerate(vis):
        xc = CX0 + 20 + (i + 0.5) * cw
        vh = v / vmax * (VOLH - 10)
        cc = UP if c >= o else DN
        d.rectangle((xc - cw * 0.36, CY1 - vh, xc + cw * 0.36, CY1), fill=tuple(int(a * 0.45 + b * 0.55) for a, b in zip(cc, BG)))
    # candles
    for i, (o, h_, l_, c, v) in enumerate(vis):
        xc = CX0 + 20 + (i + 0.5) * cw
        cc = UP if c >= o else DN
        d.line((xc, y(h_), xc, y(l_)), fill=cc, width=2)
        y0, y1 = y(max(o, c)), y(min(o, c))
        d.rectangle((xc - cw * 0.34, y0, xc + cw * 0.34, max(y1, y0 + 2)), fill=cc)

    # position line + tag
    ye = y(ENTRY)
    for xx in range(CX0, CX1, 18):
        d.line((xx, ye, xx + 10, ye), fill=POS, width=2)
    if pnl is not None:
        tag = f"LONG 12   {money(pnl)}"
        tf = font("SemiBold", 22)
        tw = d.textlength(tag, font=tf)
        tx = CX0 + 30
        d.rectangle((tx, ye - 17, tx + tw + 24, ye + 17), fill=POS)
        pc = (190, 255, 220) if pnl >= 0 else (255, 205, 205)
        d.text((tx + 12, ye - 13), "LONG 12", font=tf, fill=(255, 255, 255))
        d.text((tx + 12 + d.textlength("LONG 12   ", font=tf), ye - 13), money(pnl), font=tf, fill=pc)
    d.rectangle((CX1 + 2, ye - 16, UW, ye + 16), fill=POS)
    d.text((CX1 + 14, ye - 13), fmt(ENTRY), font=mono(22), fill=(255, 255, 255))

    # live price tag
    lc = UP if last >= ENTRY else DN
    yl = min(max(y(last), CY0 + 16), CY1 - VOLH - 16)
    for xx in range(CX0, CX1, 10):
        d.line((xx, yl, xx + 4, yl), fill=lc, width=1)
    d.rectangle((CX1 + 2, yl - 18, UW, yl + 18), fill=lc)
    d.text((CX1 + 14, yl - 14), fmt(last), font=mono(23), fill=(255, 255, 255))

    # status bar: account
    d.rectangle((0, UH - ST, UW, UH), fill=PANEL)
    d.line((0, UH - ST, UW, UH - ST), fill=LINE, width=2)
    if bal is not None:
        d.text((22, UH - ST + 10), "Account", font=font("Medium", 22), fill=DIM)
        d.text((126, UH - ST + 9), money(bal).lstrip("+"), font=mono(23), fill=(222, 226, 235))
        d.text((330, UH - ST + 10), "Open P&L", font=font("Medium", 22), fill=DIM)
        pc = UP if (pnl or 0) >= 0 else DN
        d.text((448, UH - ST + 9), money(pnl or 0), font=mono(23), fill=pc)
        d.text((UW - 300, UH - ST + 10), "Connected · CME", font=font("Regular", 22), fill=DIM)
        d.ellipse((UW - 324, UH - ST + 18, UW - 312, UH - ST + 30), fill=UP)

    if alert:
        af = font("SemiBold", 30)
        aw = d.textlength(alert, font=af)
        ax, ay = (CX1 - aw) / 2 - 20, CY0 + 30
        d.rounded_rectangle((ax, ay, ax + aw + 40, ay + 56), 10, fill=(60, 18, 22), outline=DN, width=2)
        d.text((ax + 20, ay + 11), alert, font=af, fill=(255, 210, 210))

    if flood > 0:
        red = Image.new("RGB", im.size, (205, 18, 22))
        im = Image.blend(im, red, flood * 0.78)
    return im


# ---- compositing: the screen as a lit, photographed panel ----
smask = Image.new("L", (SW, SH), 0)
ImageDraw.Draw(smask).rounded_rectangle((0, 0, SW - 1, SH - 1), 4, fill=255)
rng = np.random.default_rng(7)
GRAIN = [rng.normal(0, 1, (H, W, 1)).astype(np.float32) for _ in range(6)]


def comp(scr, idx, shake=(0, 0), tint=0.0):
    s = scr.resize((SW, SH), Image.LANCZOS).filter(ImageFilter.GaussianBlur(0.55))
    a = np.asarray(s).astype(np.float32)
    # panel falloff: a little darker toward the edges, slight lift in the blacks
    yy, xx = np.mgrid[0:SH, 0:SW]
    fall = 1 - 0.10 * (((xx - SW / 2) / (SW / 2)) ** 2 + ((yy - SH / 2) / (SH / 2)) ** 2)
    a = a * fall[..., None] + 6
    s = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
    im = base.copy()
    im.paste(s, (SX0, SY0), smask)
    # bloom: blurred copy of the screen added back, spills onto the bezel and desk
    glow = Image.new("RGB", (W, H), (0, 0, 0))
    glow.paste(s, (SX0, SY0), smask)
    glow = glow.filter(ImageFilter.GaussianBlur(26))
    a = np.asarray(im).astype(np.float32) + np.asarray(glow).astype(np.float32) * (0.22 + 0.35 * tint)
    if tint > 0:
        a = a * (1 - 0.16 * tint) + np.array([255, 30, 22], np.float32) * 0.16 * tint
    a = a + GRAIN[idx % len(GRAIN)] * 5.0
    im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
    if shake != (0, 0):
        big = im.resize((W + 40, H + 72), Image.LANCZOS)
        o = Image.new("RGB", (W, H))
        o.paste(big, (-20 + shake[0], -36 + shake[1]))
        im = o
    return im


def render(name, frames):
    d = os.path.join(OUT, f"_{name}")
    os.makedirs(d, exist_ok=True)
    for i, im in enumerate(frames):
        im.save(f"{d}/{i:04d}.png")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-framerate", str(FPS), "-i", f"{d}/%04d.png",
                    "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo", "-shortest",
                    "-c:v", "libx264", "-crf", "14", "-pix_fmt", "yuv420p", "-c:a", "aac",
                    os.path.join(OUT, f"{name}.mp4")], check=True)
    for f in os.listdir(d):
        os.remove(os.path.join(d, f))
    os.rmdir(d)


def live(o, c, t, wob):
    hi = max(o, c) + 0.5 + 0.3 * math.sin(t * 3)
    lo = min(o, c) - 0.5
    return [o, hi, lo, c, 400 + 900 * t]


os.makedirs(OUT, exist_ok=True)
last_close = hist[-1][3]
fr = 0

# A: hovering just above entry (2.8 s)
fa = []
for i in range(round(2.8 * FPS)):
    t = i / FPS
    c = last_close + 1.0 * math.sin(t * 4.7) + 0.6 * math.sin(t * 11.1)
    cands = hist + [live(last_close, c, t, 0)]
    pnl = (c - ENTRY) * PT_VAL
    fa.append(comp(ui(cands, c, bal=BAL0 + pnl, pnl=pnl), fr)); fr += 1
render("chart_a", fa)

# B: red candles press down onto the entry line (2.0 s)
fb = []
steps = [(last_close, ENTRY + 1.25), (ENTRY + 1.25, ENTRY + 0.25), (ENTRY + 0.25, ENTRY - 0.75)]
for i in range(round(2.0 * FPS)):
    t = i / FPS
    ex = []
    for j, (o, c) in enumerate(steps):
        a = min(1, max(0, (t - 0.1 - j * 0.6) / 0.4))
        if a > 0:
            cc = o + (c - o) * a
            ex.append([o, o + 0.5, min(o, cc) - 0.5, cc, 700 + 1300 * a])
    cur = (ex[-1][3] if ex else last_close) + 0.25 * math.sin(t * 13)
    pnl = (cur - ENTRY) * PT_VAL
    fb.append(comp(ui(hist + ex, cur, bal=BAL0 + pnl, pnl=pnl), fr)); fr += 1
render("chart_b", fb)

# C: the giant red candle (1.3 s): starts at 0.2 s, falls in 0.22 s, then flood + shake
fc = []
pre = [[o, o + 0.5, min(o, c) - 0.5, c, 1800] for o, c in steps]
o0 = ENTRY - 0.75
drop = 198.75                       # points; 198.75 * $24 = $4,770
for i in range(round(1.3 * FPS)):
    t = i / FPS
    a = min(1, max(0, (t - 0.2) / 0.22))
    a = a * a * (3 - 2 * a)
    c = o0 - drop * a
    ex = pre + ([[o0, o0 + 0.5, c - 3 * a, c, 1800 + 9000 * a]] if a > 0 else [])
    pnl = (c - ENTRY) * PT_VAL
    flood = min(1, max(0, (t - 0.38) / 0.25))
    sh = (0, 0)
    if 0.38 <= t < 0.85:
        amp = int(18 * (1 - (t - 0.38) / 0.47))
        sh = (random.randint(-amp, amp), random.randint(-amp, amp))
    alert = "Margin call · position closed" if t > 0.55 else None
    fc.append(comp(ui(hist + ex, c, bal=BAL0 + pnl, pnl=pnl, flood=flood * 0.85, alert=alert), fr, shake=sh, tint=flood)); fr += 1
render("chart_c", fc)

for n, f in (("a", fa[30]), ("b", fb[-1]), ("c_mid", fc[9]), ("c", fc[-1])):
    f.save(os.path.join(OUT, f"preview_chart_{n}.jpg"), quality=90)
print("screen box", SX0, SY0, SX1, SY1, "frames", len(fa), len(fb), len(fc))
