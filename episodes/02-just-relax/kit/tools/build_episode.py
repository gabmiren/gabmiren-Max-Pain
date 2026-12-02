import sys
import subprocess
#!/usr/bin/env python3
"""Config-driven episode build for Unc Trader (ffmpeg + Pillow).

usage: python3 tools/build_episode.py episodes/ep3-this-seat-taken/episode.json [out.mp4]

All paths in the config are relative to the config file's folder, except "fonts" which are
relative to the repo root. Nothing is hard-coded to a machine.

What it does
1. Cuts each segment from its source clip and applies a digital zoom/pan (zoom keys, eased).
2. Builds ONE continuous audio track from the segments (per-segment gain, optional audio taken
   from a different clip), so audio and video cannot drift.
3. Overlays the hook text and the captions (rendered with Pillow, so spelling is exact).
4. Mixes a music bed that ducks under the dialogue, then limits the peak.

Config keys (see episodes/ep3-this-seat-taken/episode.json for a worked example)
  size [w,h], fps
  segments: [{clip, in, out, zoom: [[u, zoom, cx, cy], ...], gain_db?, audio_from?: {clip, in}, sharpen?}]
       zoom keys: u = 0..1 position inside the segment; cx, cy = crop centre as a fraction of the frame
  captions: {font, size, color, stroke, stroke_width, center_x, bottom, max_width, pitch,
             lines: [{seg, in, out, text}]}        (in/out are SOURCE times inside that segment's clip)
  hook: {font, size, color, stroke, stroke_width, top, line_gap, lines: [..], until_seg | until, box?: {color, pad_x, pad_y}}
  inserts: optional still inserts are handled as normal segments: give "still": "file.png", "dur": 1.5
  music: {file, start, gain_db, duck: true, fade_out}
  loudness: {I, TP, LRA}, peak_limit (linear; 0.7 keeps the true peak under -1 dB after AAC encoding)
"""
import json, os, shutil, subprocess, sys
from PIL import Image, ImageDraw, ImageFont

cfg_path = os.path.abspath(sys.argv[1])
EP = os.path.dirname(cfg_path)
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
cfg = json.load(open(cfg_path))
OUT = os.path.abspath(sys.argv[2]) if len(sys.argv) > 2 else os.path.join(EP, "final", cfg.get("output", "episode.mp4"))
WORK = os.path.join(EP, "_work")
shutil.rmtree(WORK, ignore_errors=True)
os.makedirs(WORK)
os.makedirs(os.path.dirname(OUT), exist_ok=True)
W, H = cfg.get("size", [720, 1280])
FPS = cfg.get("fps", 24)
SR = 48000


def run(c):
    subprocess.run(c, check=True)


def ep(p):
    return p if os.path.isabs(p) else os.path.join(EP, p)


def font(spec, size):
    return ImageFont.truetype(os.path.join(ROOT, spec), size)


def zkey(keys, u):
    if len(keys) == 1:
        return keys[0][1:]
    for (u0, z0, x0, y0), (u1, z1, x1, y1) in zip(keys, keys[1:]):
        if u <= u1:
            f = 0 if u1 == u0 else (u - u0) / (u1 - u0)
            f = f * f * (3 - 2 * f)
            return z0 + (z1 - z0) * f, x0 + (x1 - x0) * f, y0 + (y1 - y0) * f
    return keys[-1][1:]


segs = cfg["segments"]
starts, t = [], 0.0
vparts, aparts = [], []
for i, s in enumerate(segs):
    dur = s["dur"] if "still" in s else s["out"] - s["in"]
    n = round(dur * FPS)
    dur = n / FPS                      # snap to whole frames so audio and video stay equal
    starts.append(t)
    t += dur
    fd = os.path.join(WORK, f"seg{i}")
    os.makedirs(fd)
    keys = s.get("zoom", [[0, 1.0, 0.5, 0.5]])
    if "still" in s:
        base = Image.open(ep(s["still"])).convert("RGB")
        frames = [base] * n
    else:
        run(["ffmpeg", "-v", "error", "-y", "-ss", str(s["in"]), "-t", str(dur + 0.2), "-i", ep(s["clip"]),
             "-vf", f"fps={FPS}", "-frames:v", str(n), f"{fd}/s%04d.png"])
        frames = None
    for k in range(n):
        im = frames[k] if frames else Image.open(f"{fd}/s{k + 1:04d}.png").convert("RGB")
        sw, sh = im.size
        z, cx, cy = zkey(keys, k / max(1, n - 1))
        # keep the 9:16 output aspect
        ch = sh / z
        cw = min(sw / z, ch * W / H) if sw / sh > W / H else sw / z
        ch = cw * H / W if cw * H / W <= sh else ch
        x0 = min(max(cx * sw - cw / 2, 0), sw - cw)
        y0 = min(max(cy * sh - ch / 2, 0), sh - ch)
        im.resize((W, H), Image.LANCZOS, box=(x0, y0, x0 + cw, y0 + ch)).save(f"{fd}/f{k:04d}.png")
    vp = os.path.join(WORK, f"v{i}.mp4")
    vf = "unsharp=5:5:0.6:5:5:0" if s.get("sharpen", True) else "null"
    run(["ffmpeg", "-v", "error", "-y", "-framerate", str(FPS), "-i", f"{fd}/f%04d.png", "-vf", vf,
         "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-pix_fmt", "yuv420p", vp])
    vparts.append(vp)
    ap = os.path.join(WORK, f"a{i}.wav")
    af = s.get("audio_from")
    if af or "still" not in s:
        aclip, ain = (af["clip"], af["in"]) if af else (s["clip"], s["in"])
        run(["ffmpeg", "-v", "error", "-y", "-ss", str(ain), "-t", str(dur), "-i", ep(aclip), "-vn",
             "-af", f"volume={s.get('gain_db', 0)}dB,apad=whole_dur={dur}", "-t", str(dur), "-ar", str(SR), "-ac", "2", ap])
    else:
        run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", f"anullsrc=r={SR}:cl=stereo", "-t", str(dur), ap])
    aparts.append(ap)
    shutil.rmtree(fd)
TOTAL = t

with open(os.path.join(WORK, "v.txt"), "w") as fh:
    fh.writelines(f"file '{p}'\n" for p in vparts)
with open(os.path.join(WORK, "a.txt"), "w") as fh:
    fh.writelines(f"file '{p}'\n" for p in aparts)
vjoined, ajoined = os.path.join(WORK, "video.mp4"), os.path.join(WORK, "dialogue.wav")
run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", os.path.join(WORK, "v.txt"), "-c", "copy", vjoined])
run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", os.path.join(WORK, "a.txt"), "-c:a", "pcm_s16le", ajoined])

# ---- text overlays ----
overlays = []
cap = cfg.get("captions")
if cap:
    f = font(cap["font"], cap["size"])
    for i, ln in enumerate(cap["lines"]):
        img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        d = ImageDraw.Draw(img)
        words, lines, cur = ln["text"].split(), [], ""
        for w in words:
            tt = (cur + " " + w).strip()
            if d.textlength(tt, font=f) <= cap["max_width"]:
                cur = tt
            else:
                lines.append(cur); cur = w
        lines.append(cur)
        y = cap["bottom"] - cap["pitch"] * len(lines) - 4          # bottom-anchored
        for l in lines:
            w = d.textlength(l, font=f)
            d.text((cap["center_x"] - w / 2, y), l, font=f, fill=tuple(cap["color"]),
                   stroke_width=cap.get("stroke_width", 2), stroke_fill=tuple(cap.get("stroke", [0, 0, 0])))
            y += cap["pitch"]
        p = os.path.join(WORK, f"cap{i}.png")
        img.save(p)
        s = segs[ln["seg"]]
        a0 = 0 if "still" in s else s["in"]
        overlays.append((p, round(starts[ln["seg"]] + ln["in"] - a0, 3), round(starts[ln["seg"]] + ln["out"] - a0, 3)))
hook = cfg.get("hook")
if hook:
    f = font(hook["font"], hook["size"])
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    for k, l in enumerate(hook["lines"]):
        w = d.textlength(l, font=f)
        if "box" in hook:   # label style: solid strip behind each line
            bx = hook["box"]; px, py = bx.get("pad_x", 14), bx.get("pad_y", 10)
            y0 = hook["top"] + k * hook.get("line_gap", 60); bb = d.textbbox(((W - w) / 2, y0), l, font=f)
            d.rectangle((bb[0] - px, bb[1] - py, bb[2] + px, bb[3] + py), fill=tuple(bx.get("color", [0, 0, 0])) + (255,))
        d.text(((W - w) / 2, hook["top"] + k * hook.get("line_gap", 60)), l, font=f, fill=tuple(hook["color"]),
               stroke_width=hook.get("stroke_width", 4), stroke_fill=tuple(hook.get("stroke", [0, 0, 0])))
    p = os.path.join(WORK, "hook.png")
    img.save(p)
    end = starts[hook["until_seg"]] if "until_seg" in hook else hook.get("until", 4.0)
    overlays.append((p, 0.0, end))

# labels: free text at a fixed spot for a window of the timeline (e.g. a counter in a corner)
# labels: [{text, seg, in, out (source times in that segment) | t0, t1 (timeline seconds), x, y, font, size, color, stroke, stroke_width, anchor: "l"|"r"|"c"}]
for i, lb in enumerate(cfg.get("labels", [])):
    f = font(lb["font"], lb["size"])
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    w = d.textlength(lb["text"], font=f)
    x = lb["x"] - (w if lb.get("anchor") == "r" else w / 2 if lb.get("anchor") == "c" else 0)
    d.text((x, lb["y"]), lb["text"], font=f, fill=tuple(lb.get("color", [255, 255, 255])),
           stroke_width=lb.get("stroke_width", 3), stroke_fill=tuple(lb.get("stroke", [0, 0, 0])))
    p = os.path.join(WORK, f"label{i}.png")
    img.save(p)
    if "seg" in lb:
        sg = segs[lb["seg"]]; a0 = 0 if "still" in sg else sg["in"]
        t0, t1 = starts[lb["seg"]] + lb["in"] - a0, starts[lb["seg"]] + lb["out"] - a0
    else:
        t0, t1 = lb["t0"], lb["t1"]
    overlays.append((p, round(t0, 3), round(t1, 3)))

inputs, fc, last = ["-i", vjoined, "-i", ajoined], [], "0:v"
for k, (png, s0, s1) in enumerate(overlays):
    inputs += ["-i", png]
    fc.append(f"[{last}][{k + 2}:v]overlay=0:0:enable='between(t,{s0},{s1})'[v{k}]")
    last = f"v{k}"
ln = cfg.get("loudness", {"I": -14, "TP": -1.5, "LRA": 11})
# sfx: one-shots placed on the timeline, mixed in after the dialogue is levelled
# sfx: [{file, t (timeline seconds) | seg + at (source time in that segment), gain_db}]
sfx = cfg.get("sfx", [])
# "loudness": false skips loudnorm (for near-silent episodes, where it would pump up room noise)
_ln = f"loudnorm=I={ln['I']}:TP={ln['TP']}:LRA={ln['LRA']}," if ln else ""
fc.append(f"[1:a]{_ln}aresample={SR}[{'dlg0' if sfx else 'dlg'}]")   # resample BEFORE mixing
if sfx:
    import numpy as np
    track = np.zeros((int(TOTAL * SR) + SR, 2), dtype=np.float64)
    for x in sfx:
        src = ep(x["file"]) if os.path.exists(ep(x["file"])) else os.path.join(ROOT, x["file"])   # episode folder first, then repo root (tools/sfx)
        if not os.path.exists(src):
            sys.exit(f"sfx file not found: {x['file']}")
        raw = subprocess.run(["ffmpeg", "-v", "error", "-i", src, "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"],
                             capture_output=True).stdout
        a = np.frombuffer(raw, dtype=np.float32).reshape(-1, 2) * 10 ** (x.get("gain_db", -9) / 20)
        if "seg" in x:
            sg = segs[x["seg"]]; t = starts[x["seg"]] + x["at"] - (0 if "still" in sg else sg["in"])
        else:
            t = x["t"]
        i0 = int(round(t * SR)); n = min(len(a), len(track) - i0)
        if n > 0:
            track[i0:i0 + n] += a[:n]
    sp = os.path.join(WORK, "sfx.f32")
    track[:int(TOTAL * SR)].astype(np.float32).tofile(sp)
    si = sum(1 for z in inputs if z == "-i")
    inputs += ["-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", sp]
    fc.append(f"[dlg0][{si}:a]amix=inputs=2:normalize=0:duration=first[dlg]")
limit = cfg.get("peak_limit", 0.7)
mus = cfg.get("music")
if mus:
    mi = sum(1 for z in inputs if z == "-i")
    inputs += ["-i", ep(mus["file"])]
    st = mus.get("start", 0)
    fc.append(f"[{mi}:a]atrim={st}:{st + TOTAL:.3f},asetpts=PTS-STARTPTS,volume={mus.get('gain_db', -10)}dB,"
              f"afade=t=out:st={TOTAL - mus.get('fade_out', 1.2):.3f}:d={mus.get('fade_out', 1.2)},aresample={SR}[mus]")
    if mus.get("duck", True):
        fc.append("[dlg]asplit=2[d1][d2]")
        fc.append("[mus][d2]sidechaincompress=threshold=0.02:ratio=5:attack=15:release=350[musd]")
        fc.append(f"[d1][musd]amix=inputs=2:normalize=0:duration=first,alimiter=limit={limit}:level=0[a]")
    else:
        fc.append(f"[dlg][mus]amix=inputs=2:normalize=0:duration=first,alimiter=limit={limit}:level=0[a]")
else:
    fc.append(f"[dlg]alimiter=limit={limit}:level=0[a]")
run(["ffmpeg", "-v", "error", "-y", *inputs, "-filter_complex", ";".join(fc), "-map", f"[{last}]", "-map", "[a]",
     "-t", f"{TOTAL:.3f}", "-c:v", "libx264", "-preset", "veryfast", "-crf", "17", "-pix_fmt", "yuv420p", "-r", str(FPS),
     "-c:a", "aac", "-b:a", "192k", "-ar", str(SR), "-movflags", "+faststart", OUT])
if not cfg.get("keep_work"):
    shutil.rmtree(WORK, ignore_errors=True)
print(f"done {OUT}  ({TOTAL:.2f}s, {len(segs)} shots, avg {TOTAL / len(segs):.2f}s)")
