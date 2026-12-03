#!/usr/bin/env python3
"""Ep 4 'pov: you check bros trading journal' edit builder.
Renders still pages with handheld motion and handwriting in Pillow, cuts clips with ffmpeg,
then mixes sfx and music. Output: out/ep4_vN.mp4 (1080x1920, 30 fps)."""
import json, math, os, subprocess, sys, random
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS = 1080, 1920, 30
ROOT = os.path.dirname(os.path.abspath(__file__))
CFG = json.load(open(os.path.join(ROOT, sys.argv[1] if len(sys.argv) > 1 else 'cfg.json')))
F_HOOK = os.path.join(ROOT, 'fonts/Montserrat-ExtraBold.ttf')
F_HAND = os.path.join(ROOT, 'fonts/Caveat-SemiBold.ttf')
TMP = os.path.join(ROOT, 'tmp'); os.makedirs(TMP, exist_ok=True)
OUT = os.path.join(ROOT, 'out'); os.makedirs(OUT, exist_ok=True)

def sh(cmd):
    r = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    if r.returncode:
        print(r.stderr[-2000:]); sys.exit(1)
    return r.stdout

def hook_png(text, path):
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    size = CFG['hook']['size']
    f = ImageFont.truetype(F_HOOK, size)
    # wrap to max width
    words, lines, cur = text.split(), [], ''
    for w in words:
        t = (cur + ' ' + w).strip()
        if d.textlength(t, font=f) > CFG['hook']['max_w'] and cur:
            lines.append(cur); cur = w
        else:
            cur = t
    lines.append(cur)
    y = CFG['hook']['y']
    for ln in lines:
        tw = d.textlength(ln, font=f)
        d.text(((W - tw) / 2, y), ln, font=f, fill='white', stroke_width=CFG['hook']['stroke'], stroke_fill='black')
        y += int(size * 1.18)
    im.save(path)

def page_base(p):
    im = Image.open(os.path.join(ROOT, p['img'])).convert('RGB')
    # fit to cover 1080x1920 at a working scale of 1.25x for motion headroom
    scale = max(W / im.width, H / im.height) * 1.25
    im = im.resize((round(im.width * scale), round(im.height * scale)), Image.LANCZOS)
    # handwriting header, drawn on the paper so it moves with it
    hw = p.get('header')
    if hw:
        layer = Image.new('RGBA', im.size, (0, 0, 0, 0))
        d = ImageDraw.Draw(layer)
        f = ImageFont.truetype(F_HAND, round(hw['size'] * scale / (W / 1536)))
        d.text((0, 0), hw['text'], font=f, fill=tuple(hw.get('rgb', [28, 48, 120])) + (235,))
        bbox = layer.getbbox()
        layer = layer.crop(bbox).rotate(hw.get('rot', -3), expand=True, resample=Image.BICUBIC)
        layer = layer.filter(ImageFilter.GaussianBlur(0.6))
        x = round(hw['x'] * im.width); y = round(hw['y'] * im.height)
        im.paste(layer, (x, y), layer)
    return im

def render_page(p, idx):
    base = page_base(p)
    n = round(p['dur'] * FPS)
    rnd = random.Random(idx * 7 + 3)
    ph = [rnd.uniform(0, 6.28) for _ in range(4)]
    fdir = os.path.join(TMP, f'page{idx}'); os.makedirs(fdir, exist_ok=True)
    cx, cy = p.get('focus', [0.5, 0.5])
    for i in range(n):
        t = i / FPS
        # landing punch then slow push in
        punch = CFG['punch']
        if t < punch['dur']:
            k = t / punch['dur']; k = 1 - (1 - k) ** 3
            s = punch['from'] + (1.0 - punch['from']) * k
        else:
            s = 1.0 + (t - punch['dur']) * CFG['push_per_s']
        s *= 0.8 * p.get('zoom', 1.0)  # base is 1.25x oversized; 0.8 brings it to exactly cover at s=1
        # handheld shake in output pixels
        a = CFG['shake_px']
        dx = a * (math.sin(2 * math.pi * 0.9 * t + ph[0]) + 0.5 * math.sin(2 * math.pi * 2.3 * t + ph[1]))
        dy = a * (math.sin(2 * math.pi * 0.7 * t + ph[2]) + 0.5 * math.sin(2 * math.pi * 1.9 * t + ph[3]))
        rot = CFG['shake_rot'] * math.sin(2 * math.pi * 0.5 * t + ph[1])
        cw, chh = W / s, H / s
        x0 = cx * base.width - cw / 2 - dx / s
        y0 = cy * base.height - chh / 2 - dy / s
        x0 = min(max(x0, 0), base.width - cw); y0 = min(max(y0, 0), base.height - chh)
        fr = base.crop((round(x0), round(y0), round(x0 + cw), round(y0 + chh))).resize((W, H), Image.BILINEAR)
        if abs(rot) > 0.01:
            fr = fr.rotate(rot, resample=Image.BICUBIC).crop((14, 25, W - 14, H - 25)).resize((W, H), Image.BILINEAR)
        fr.save(os.path.join(fdir, f'{i:04d}.jpg'), quality=93)
    out = os.path.join(TMP, f'seg{idx}.mp4')
    sh(f'ffmpeg -v error -y -framerate {FPS} -i {fdir}/%04d.jpg -f lavfi -i anullsrc=r=48000:cl=stereo '
       f'-vf "noise=alls=5:allf=t,format=yuv420p" -t {p["dur"]} -c:v libx264 -preset medium -crf 16 -c:a aac -shortest {out}')
    return out

def render_clip(c, idx, hook=None):
    out = os.path.join(TMP, f'seg{idx}.mp4')
    vf = f'scale={W}:{H}:flags=lanczos,fps={FPS},eq=contrast=1.03:saturation=1.02'
    if c.get('zoom'):
        z = c['zoom']; fx, fy = c.get('focus', [0.5, 0.5])
        vf = (f"crop=iw/{z}:ih/{z}:'min(max(iw*{fx}-iw/{z}/2,0),iw-iw/{z})':'min(max(ih*{fy}-ih/{z}/2,0),ih-ih/{z})',"
              + vf)
    inputs = f'-ss {c["in"]} -t {c["dur"]} -i {os.path.join(ROOT, c["src"])}'
    if hook:
        sh(f'ffmpeg -v error -y {inputs} -i {hook} -filter_complex "[0:v]{vf}[v];[v][1:v]overlay=0:0,format=yuv420p[o]" '
           f'-map "[o]" -map 0:a -af "volume={c.get("gain_db",0)}dB,apad,atrim=end={c["dur"]}" -frames:v {round(c["dur"]*FPS)} -ar 48000 -ac 2 -c:v libx264 -preset medium -crf 16 -c:a aac {out}')
    else:
        sh(f'ffmpeg -v error -y {inputs} -vf "{vf},format=yuv420p" -af "volume={c.get("gain_db",0)}dB,apad,atrim=end={c["dur"]}" -frames:v {round(c["dur"]*FPS)} -ar 48000 -ac 2 '
           f'-c:v libx264 -preset medium -crf 16 -c:a aac {out}')
    return out


FLASH = {-4: 0.06, -3: 0.32, -2: 0.58, -1: 0.76, 0: 0.86, 1: 0.7, 2: 0.52, 3: 0.35, 4: 0.2, 5: 0.1, 6: 0.04}

def apply_flashes(src, times):
    """White bloom flash centred on each cut, curve measured from the reference reel (about 12 frames)."""
    import numpy as np, cv2
    amt = {}
    for t, g in times:
        c = round(t * FPS)
        for k, a in FLASH.items():
            amt[c + k] = max(amt.get(c + k, 0), min(a * g, 1.0))
    out = os.path.join(TMP, 'flashed.mp4')
    dec = subprocess.Popen(f'ffmpeg -v error -i {src} -f rawvideo -pix_fmt rgb24 -', shell=True, stdout=subprocess.PIPE)
    enc = subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r {FPS} -i - -i {src} -map 0:v -map 1:a '
                           f'-c:v libx264 -preset medium -crf 16 -pix_fmt yuv420p -c:a copy {out}', shell=True, stdin=subprocess.PIPE)
    i = 0
    while True:
        buf = dec.stdout.read(W * H * 3)
        if len(buf) < W * H * 3:
            break
        a = amt.get(i, 0)
        if a > 0:
            fr = np.frombuffer(buf, np.uint8).reshape(H, W, 3).astype(np.float32)
            glow = cv2.GaussianBlur(fr, (0, 0), 18)
            fr = np.maximum(fr, glow)  # bloom
            bright = fr.mean() / 255
            fr = fr * (1 + 2.6 * a * (1 - 0.75 * bright))  # exposure push, gentler on bright pages so the reveal stays readable
            fr = fr + (255 - fr) * (a ** 1.6) * (0.75 - 0.35 * bright)
            buf = fr.clip(0, 255).astype(np.uint8).tobytes()
        enc.stdin.write(buf); i += 1
    enc.stdin.close(); enc.wait(); dec.wait()
    return out

def main():
    hook = os.path.join(TMP, 'hook.png'); hook_png(CFG['hook']['text'], hook)
    segs, t, starts = [], 0.0, []
    for i, s in enumerate(CFG['segments']):
        starts.append(t)
        if s['type'] == 'clip':
            segs.append(render_clip(s, i, hook if s.get('hook') else None))
        elif s['type'] == 'flip2d':
            from build_flip import render_flip
            fdir = os.path.join(TMP, f'flip{i}')
            render_flip(os.path.join(ROOT, s['a']), os.path.join(ROOT, s['b']), s['poly'], s['zoom'], s['focus'],
                        s['dur'], s['t0'], s['turn'], fdir, FPS)
            out = os.path.join(TMP, f'seg{i}.mp4')
            sh(f'ffmpeg -v error -y -framerate {FPS} -i {fdir}/%04d.jpg -f lavfi -i anullsrc=r=48000:cl=stereo '
               f'-vf "noise=alls=5:allf=t,format=yuv420p" -t {s["dur"]} -c:v libx264 -preset medium -crf 16 -c:a aac -shortest {out}')
            segs.append(out)
        else:
            segs.append(render_page(s, i))
        t += s['dur']
    total = t
    lst = os.path.join(TMP, 'list.txt')
    open(lst, 'w').write(''.join(f"file '{p}'\n" for p in segs))
    nomusic = os.path.join(TMP, 'concat.mp4')
    sh(f'ffmpeg -v error -y -f concat -safe 0 -i {lst} -c:v libx264 -preset medium -crf 16 -c:a aac -ar 48000 {nomusic}')
    if CFG.get('flashes'):
        nomusic = apply_flashes(nomusic, [(starts[f['seg']] + f.get('offset', 0), f.get('strength', 1.0)) for f in CFG['flashes']])
    # audio mix: base track + sfx + music
    ins, fl, labels = [f'-i {nomusic}'], [], ['[0:a]']
    k = 1
    for sfx in CFG['sfx']:
        at = starts[sfx['seg']] + sfx.get('offset', 0)
        ins.append(f'-i {sfx["file"]}')
        fl.append(f'[{k}:a]aformat=sample_rates=48000:channel_layouts=stereo,volume={sfx["gain_db"]}dB,adelay={int(at*1000)}|{int(at*1000)}[s{k}]')
        labels.append(f'[s{k}]'); k += 1
    m = CFG.get('music')
    if m:
        at = starts[m['seg']]
        ins.append(f'-i {m["file"]}')
        fl.append(f'[{k}:a]aformat=sample_rates=48000:channel_layouts=stereo,atrim=start={m.get("in",0)},asetpts=PTS-STARTPTS,'
                  f'volume={m["gain_db"]}dB,afade=t=in:d=0.05,afade=t=out:st={total-at-m["fade_out"]}:d={m["fade_out"]},'
                  f'adelay={int(at*1000)}|{int(at*1000)}[mu]')
        labels.append('[mu]'); k += 1
    fl.append(f'{"".join(labels)}amix=inputs={len(labels)}:normalize=0:duration=first,'
              f'alimiter=limit={CFG["limit"]}:attack=1:release=60:level=disabled,aresample=192000,alimiter=limit={CFG["limit"]}:attack=1:release=40:level=disabled,aresample=48000,atrim=end={total}[a]')
    out = os.path.join(OUT, CFG['out'])
    sh(f'ffmpeg -v error -y {" ".join(ins)} -filter_complex "{";".join(fl)}" -map 0:v -map "[a]" -t {total} -c:v libx264 -preset medium -crf 17 -c:a aac -b:a 192k -movflags +faststart {out}')
    print('done', out, round(total, 2), 'starts', [round(x, 2) for x in starts])

main()
