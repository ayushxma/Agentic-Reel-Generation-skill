#!/usr/bin/env python3
"""Code-drawn 2D renderer: storyboard.json + voice -> MP4. Every frame is drawn here; no video-generation AI."""
import argparse, json, math, os, random, re, subprocess, tempfile, wave
from functools import lru_cache
import numpy as np
from PIL import Image, ImageDraw, ImageFont, features

SIZES = {"9:16": (1080, 1920), "16:9": (1920, 1080), "1:1": (1080, 1080), "4:5": (1080, 1350)}
SR, SS = 48000, 2  # audio rate, supersampling for smooth edges

# Original cast. Add characters here; never copy an existing franchise design.
CAST = {
    "meher": dict(skin=(196, 134, 96), hair=(38, 22, 30), top=(32, 140, 112), legs=(236, 214, 170), style="braids"),
    "kabir": dict(skin=(168, 108, 74), hair=(24, 18, 20), top=(116, 72, 170), legs=(52, 62, 92), style="curls"),
    "dadi":  dict(skin=(184, 126, 92), hair=(205, 205, 210), top=(150, 48, 74), legs=(150, 48, 74), style="bun"),
}
MOODS = {"day": ((132, 205, 232), (255, 232, 180), (112, 164, 92)),
         "evening": ((92, 62, 128), (244, 140, 96), (84, 92, 72)),
         "night": ((8, 12, 34), (34, 48, 84), (20, 30, 34)),
         "horror": ((20, 2, 8), (100, 14, 24), (16, 8, 12))}
SETS = ("village", "room", "road")

def run(cmd): subprocess.run(cmd, check=True)

def decode(path):
    raw = subprocess.check_output(["ffmpeg", "-v", "error", "-i", path, "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"])
    return np.frombuffer(raw, np.float32).copy()

@lru_cache(None)
def font(size, deva=False):
    names = (["/usr/share/fonts/truetype/noto/NotoSansDevanagari-Bold.ttf", "C:/Windows/Fonts/Nirmala.ttc"] if deva else
             ["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", "C:/Windows/Fonts/arialbd.ttf",
              "/System/Library/Fonts/Supplemental/Arial Bold.ttf"])
    for n in names:
        if os.path.exists(n):
            return ImageFont.truetype(n, size)
    raise SystemExit(f"No {'Devanagari' if deva else 'Latin'} font found; install Noto Sans.")

def parse_script(path):
    words, line_no = [], 0
    for line in open(path, encoding="utf-8"):
        line = line.strip()
        if not line or re.match(r"^\[PART\s+\d+\]$", line, re.I):
            continue
        # marks may wrap several words: ^mat kholna^
        for m in re.finditer(r"\*([^*]+)\*|\^([^^]+)\^|([^\s*^]+)", line):
            text = m.group(1) or m.group(2) or m.group(3)
            style = "clue" if m.group(1) else "danger" if m.group(2) else None
            for w in text.split():
                letters = re.sub(r"[^A-Za-z]", "", w)
                s = style or ("shock" if len(letters) >= 3 and letters.isupper() and letters != "CCTV" else "normal")
                if not re.search(r"\w", w) and words and words[-1]["line"] == line_no:
                    words[-1]["w"] += w  # keep stray punctuation with its word
                else:
                    words.append(dict(w=w, style=s, line=line_no))
        line_no += 1
    if not words:
        raise SystemExit("Script has no spoken lines.")
    return words

def time_words(words, dur, timings):
    if timings:  # map measured word times onto script words by position
        t = json.load(open(timings, encoding="utf-8"))
        if not t: raise SystemExit("timings file is empty")
        x = np.linspace(0, 1, len(t) + 1)
        edges = np.interp(np.linspace(0, 1, len(words) + 1), x, [a["start"] for a in t] + [t[-1]["end"]])
    else:  # estimate from word length and pauses
        wt = [len(w["w"]) + 2 + (6 if w["w"].endswith(("...", "?", "!", ".")) else 0) for w in words]
        edges = np.concatenate([[0], np.cumsum(wt)]) / sum(wt) * dur
    for w, a, b in zip(words, edges[:-1], edges[1:]):
        w["start"], w["end"] = float(a), float(b)

def scenery(W, H, scene):
    top, bot, ground = MOODS[scene["mood"]]
    k = np.linspace(0, 1, H)[:, None, None]
    img = Image.fromarray((np.array(top) * (1 - k) + np.array(bot) * k).astype(np.uint8).repeat(W, 1))
    d = ImageDraw.Draw(img)
    rng = random.Random(scene.get("seed", 7))
    u, gy = min(W, H) / 100, int(H * .74)
    night = scene["mood"] in ("night", "horror")
    shade = lambda c, f: tuple(int(v * f) for v in c)
    if scene["set"] == "room":
        wall = tuple((a + b) // 2 for a, b in zip(bot, (170, 140, 120)))
        d.rectangle([0, 0, W, gy], fill=shade(wall, .7 if night else 1))
        d.rectangle([W*.08, H*.2, W*.34, H*.42], fill=top, outline=(70, 42, 30), width=int(u*1.5))
        d.line([W*.21, H*.2, W*.21, H*.42], fill=(70, 42, 30), width=int(u))
        d.rectangle([W*.7, H*.34, W*.9, gy], fill=(94, 54, 36), outline=(52, 30, 22), width=int(u))
        d.ellipse([W*.73, H*.53, W*.75, H*.545], fill=(224, 180, 80))
    else:
        cx, cy, r = W*.78, H*.17, u*8
        d.ellipse([cx-r, cy-r, cx+r, cy+r], fill=(232, 230, 206) if night else (255, 214, 92))
        if night:
            for _ in range(90):
                x, y = rng.uniform(0, W), rng.uniform(0, H*.45)
                d.ellipse([x, y, x+u*.3, y+u*.3], fill=(210, 214, 230))
        for i in range(5):  # houses
            x, w, h = W*(i*.22-.04), W*rng.uniform(.14, .2), H*rng.uniform(.08, .16)
            d.rectangle([x, gy-h, x+w, gy], fill=shade(ground, .75))
            d.polygon([(x-u*2, gy-h), (x+w/2, gy-h-u*9), (x+w+u*2, gy-h)], fill=shade(ground, .55))
            d.rectangle([x+w*.35, gy-h*.6, x+w*.6, gy-h*.3], fill=(245, 190, 80) if night else shade(bot, .8))
    d.rectangle([0, gy, W, H], fill=ground)
    if scene["set"] == "road":
        d.polygon([(W*.4, gy), (W*.6, gy), (W*1.05, H), (-W*.05, H)], fill=(52, 50, 58))
        for i in range(5):
            y = gy + (H-gy) * (i/5)
            d.line([W/2, y, W/2, y+(H-gy)*.1], fill=(230, 210, 120), width=int(u*(.6+i*.3)))
    return img

def character(d, c, x, y, u, t, mouth, emotion, phase):
    """x,y = feet. u = unit. mouth 0..1 from voice loudness."""
    y += math.sin(t*2.2 + phase) * u * .5
    line, ow = (28, 16, 24), max(2, int(u*.5))
    box = lambda cx, cy, rx, ry: [x+(cx-rx)*u, y+(cy-ry)*u, x+(cx+rx)*u, y+(cy+ry)*u]
    oval = lambda cx, cy, rx, ry, fill, out=line: d.ellipse(box(cx, cy, rx, ry), fill=fill, outline=out, width=ow if out else 1)
    P = lambda *pts: [(x+a*u, y+b*u) for a, b in pts]
    oval(0, 0, 10, 2, (0, 0, 0, 70), None)
    for s in (-1, 1):
        d.line(P((s*3, -13), (s*3.5, -1)), fill=c["legs"], width=int(u*3.6))
        oval(s*4, -.5, 3, 1.5, (60, 36, 34))
        wave_ = math.sin(t*3 + phase)*1.2
        hand = (s*11, -27 + wave_) if emotion == "scared" else (s*9.5, -14 + wave_*.4)
        d.line(P((s*5.5, -26), hand), fill=c["top"], width=int(u*3))
        oval(hand[0], hand[1], 1.8, 1.8, c["skin"])
    d.polygon(P((-6, -30), (6, -30), (8.5, -12), (-8.5, -12)), fill=c["top"], outline=line)
    hy = -41
    if c["style"] == "braids":
        for s in (-1, 1):
            for i in range(4):
                oval(s*(10.5+i*.5) + math.sin(t*2+i)*.3, hy+3+i*3.6, 2.4-i*.25, 2.4, c["hair"])
    if c["style"] == "bun": oval(0, hy-12, 5, 4.5, c["hair"])
    oval(0, hy, 11, 11.5, c["skin"])
    d.pieslice(box(0, hy-1, 11.6, 11.8), 195, 345, fill=c["hair"])
    if c["style"] == "curls":
        for i in range(7):
            a = math.pi*(1.08 + i*.14)
            oval(10*math.cos(a), hy+10*math.sin(a), 3.3, 3.3, c["hair"], None)
    blink = (t + phase) % 3.7 < .12
    wide = 1.35 if emotion == "scared" else 1
    for s in (-1, 1):
        ex, ey = s*4.2, hy+.5
        if blink:
            d.line(P((ex-2, ey), (ex+2, ey)), fill=line, width=ow)
        else:
            oval(ex, ey, 2.3*wide, 2.7*wide, (255, 255, 255))
            oval(ex, ey+.3, 1.2, 1.4 if emotion != "scared" else .8, line, None)
        tilt = {"scared": -1.4, "angry": 1.4}.get(emotion, 0) * s
        d.line(P((ex-2.3, ey-4.3+tilt*(1 if s > 0 else 1)), (ex+2.3, ey-4.3-tilt)), fill=line, width=ow)
    if mouth > .08:
        oval(0, hy+7, 2.2+mouth, .7+mouth*2.6, (96, 24, 34))
    elif emotion == "happy":
        d.arc(box(0, hy+5, 3.5, 2.8), 15, 165, fill=line, width=ow)
    else:
        d.arc(box(0, hy+8.5, 3, 2), 195, 345, fill=line, width=ow)

def jugnu(d, x, y, u, t):
    """Original sidekick: a floating lantern-firefly."""
    x, y = x + math.sin(t*1.3)*u*3, y + math.sin(t*2.6)*u*2
    for r, a in ((9, 30), (6.5, 55), (4.5, 90)):
        d.ellipse([x-r*u, y-r*u, x+r*u, y+r*u], fill=(255, 220, 90, a))
    d.rounded_rectangle([x-3*u, y-3.5*u, x+3*u, y+3.5*u], radius=2*u, fill=(255, 226, 110), outline=(80, 52, 20), width=int(u*.6))
    for s in (-1, 1):
        f = math.sin(t*22)*1.2
        d.ellipse([x+(s*5-2.5)*u, y-(3+f)*u, x+(s*5+2.5)*u, y+(1-f)*u], fill=(220, 240, 255, 170))
        d.ellipse([x+(s*1.3-.5)*u, y-u, x+(s*1.3+.5)*u, y], fill=(50, 30, 20))

def shadow_ghost(d, W, H, u, t, p):
    x, y = W*(.92 - .12*p), H*.56 + math.sin(t*1.7)*u*2
    d.polygon([(x-12*u, y+30*u), (x-8*u, y-14*u), (x, y-20*u), (x+8*u, y-14*u), (x+12*u, y+30*u),
               (x+6*u, y+24*u), (x, y+31*u), (x-6*u, y+24*u)], fill=(4, 0, 8, int(70+150*p)))
    for s in (-1, 1):
        d.ellipse([x+(s*3.5-1.3)*u, y-9*u, x+(s*3.5+1.3)*u, y-7.5*u], fill=(255, 50, 50, int(120+135*p)))

def captions(img, words, t, W, H):
    """Show 3-word chunks; the spoken word lights up."""
    i = max((k for k, w in enumerate(words) if w["start"] <= t), default=0)
    idx = [k for k, w in enumerate(words) if w["line"] == words[i]["line"]]
    n = idx.index(i) // 3 * 3
    chunk = [words[k] for k in idx[n:n+3]]
    d = ImageDraw.Draw(img, "RGBA")
    deva = any(re.search(r"[\u0900-\u097F]", w["w"]) for w in chunk)
    size = int(min(W, H) * .068)
    while True:
        f = font(size, deva)
        widths, gap = [d.textlength(w["w"], font=f) for w in chunk], size*.35
        total = sum(widths) + gap*(len(chunk)-1)
        if total <= W*.82 or size <= 20: break
        size -= 2
    x, y = (W-total)/2, H*(.45 if H/W > 1.5 else .8)
    d.rounded_rectangle([x-24, y-16, x+total+24, y+size*1.4], radius=20, fill=(0, 0, 0, 160))
    colors = {"clue": (255, 205, 40), "danger": (255, 66, 70), "shock": (255, 66, 70), "normal": (255, 255, 255)}
    for w, wd in zip(chunk, widths):
        now = w is words[i]
        fill = colors[w["style"]] if now or w["style"] != "normal" else (185, 185, 190)
        d.text((x, y - (size*.08 if now else 0)), w["w"], font=f, fill=fill, stroke_width=max(2, size//14), stroke_fill=(0, 0, 0))
        x += wd + gap

def sound_bed(n, mood_at, shocks):
    """Procedural ambience: soft tune for cartoon scenes, drone for night/horror, stings on shocks."""
    t = np.arange(n) / SR
    drone = (np.sin(2*np.pi*55*t) + .7*np.sin(2*np.pi*57.5*t)) * (.6 + .4*np.sin(2*np.pi*.18*t)) * .22
    beat = t % .5
    notes = np.array([262, 330, 392, 440, 392, 330])[(t // .5).astype(int) % 6]
    tune = np.sin(2*np.pi*notes*beat) * np.exp(-beat*7) * np.minimum(1, beat*200) * .25
    dark = np.zeros(n)
    for a, b, mood in mood_at:
        dark[int(a*SR):int(b*SR)] = mood in ("night", "horror")
    k = SR // 4
    c = np.cumsum(np.concatenate([np.zeros(k), dark]))
    dark = (c[k:] - c[:-k]) / k  # crossfade between beds
    bed = drone*dark + tune*(1-dark)
    for s in shocks:
        a = int(s*SR); b = min(n, a + int(1.1*SR)); d = t[:b-a]
        bed[a:b] += .5 * np.exp(-d*4) * np.sin(2*np.pi*(90 - 30*d)*d)
    return np.clip(bed, -1, 1)

def validate(sb):
    scenes = sb.get("scenes")
    if not scenes: raise SystemExit("storyboard needs a non-empty 'scenes' list")
    for k, s in enumerate(scenes):
        bad = [n for n in s.get("characters", []) if n not in CAST]
        if s.get("set") not in SETS or s.get("mood") not in MOODS or bad or not s.get("lines", 0) > 0:
            raise SystemExit(f"scene {k+1}: set={SETS}, mood={tuple(MOODS)}, characters={tuple(CAST)}, lines>0")

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--script", required=True); p.add_argument("--voice", required=True)
    p.add_argument("--storyboard", required=True); p.add_argument("--timings")
    p.add_argument("--ratio", choices=SIZES, default="9:16"); p.add_argument("--fps", type=int, default=24)
    p.add_argument("--out", default="final.mp4")
    a = p.parse_args()
    W, H = SIZES[a.ratio]
    voice = decode(a.voice); dur = len(voice)/SR
    words = parse_script(a.script); time_words(words, dur, a.timings)
    if any(re.search(r"[\u0900-\u097F]", w["w"]) for w in words) and not features.check("raqm"):
        raise SystemExit("Pillow lacks raqm: Devanagari would render broken. Use Roman Hinglish captions.")
    sb = json.load(open(a.storyboard, encoding="utf-8")); validate(sb)
    nlines = words[-1]["line"] + 1
    if sum(s["lines"] for s in sb["scenes"]) != nlines:
        raise SystemExit(f"scene 'lines' must add up to {nlines}")
    spans, first = [], 0
    for s in sb["scenes"]:
        ws = [w for w in words if first <= w["line"] < first + s["lines"]]
        spans.append([0 if not spans else ws[0]["start"], 0, s]); first += s["lines"]
    for k, sp in enumerate(spans):
        sp[1] = spans[k+1][0] if k+1 < len(spans) else dur
    # a shock starts a run of marked words, not every word in it
    shocks = [w["start"] for k, w in enumerate(words) if w["style"] in ("danger", "shock")
              and (k == 0 or words[k-1]["style"] not in ("danger", "shock"))]
    hop = SR // a.fps
    loud = np.array([np.sqrt(np.mean(voice[i:i+hop]**2)) for i in range(0, len(voice), hop)])
    loud = np.clip(loud / (np.percentile(loud, 95) + 1e-9), 0, 1)

    with tempfile.TemporaryDirectory() as tmp:
        bed = os.path.join(tmp, "bed.wav")
        with wave.open(bed, "wb") as f:
            f.setnchannels(1); f.setsampwidth(2); f.setframerate(SR)
            f.writeframes((sound_bed(len(voice), [(x, y, s["mood"]) for x, y, s in spans], shocks)*32767).astype(np.int16).tobytes())
        cmd = ["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(a.fps),
               "-i", "-", "-i", a.voice, "-i", bed, "-filter_complex",
               # duck the bed under the voice, then normalise for Shorts
               "[1:a]aformat=channel_layouts=mono,aresample=48000,asplit[v][key];[2:a]volume=0.35[b];"
               "[b][key]sidechaincompress=threshold=0.03:ratio=6:release=300[d];"
               "[v][d]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11[out]",
               "-map", "0:v", "-map", "[out]", "-c:v", "libx264", "-preset", "medium", "-crf", "19",
               "-pix_fmt", "yuv420p", "-c:a", "aac", "-ar", "48000", "-b:a", "192k", "-movflags", "+faststart",
               "-t", f"{dur:.3f}", a.out]
        proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
        cache, k = {}, 0
        for n in range(math.ceil(dur*a.fps)):
            t = n / a.fps
            while k+1 < len(spans) and t >= spans[k][1]: k += 1
            start, end, s = spans[k]
            prog = min(1, (t-start)/max(.1, end-start))
            if k not in cache: cache = {k: scenery(W*SS, H*SS, s)}
            img = cache[k].copy(); d = ImageDraw.Draw(img, "RGBA")
            u = min(W, H)*SS/100
            if s.get("ghost"): shadow_ghost(d, W*SS, H*SS, u, t, prog)
            names = s.get("characters", [])
            speaking = s.get("speaker")  # narration: speaker null -> nobody lip-syncs
            for j, name in enumerate(names):
                x = W*SS*(j+1)/(len(names)+1)
                character(d, CAST[name], x, H*SS*.82, u*(.9 if len(names) < 3 else .72), t,
                          float(loud[min(n, len(loud)-1)]) if name == speaking else 0,
                          s.get("emotion", "happy"), j*1.9)
            if s.get("jugnu"): jugnu(d, W*SS*.22, H*SS*.34, u, t)
            zoom = 1 + .09*(prog if s.get("camera", "push") == "push" else 1-prog)
            cw, ch = W*SS/zoom, H*SS/zoom
            since = min((t-x for x in shocks if t >= x), default=9)
            sx = math.sin(n*2.7)*u*1.4*(1-since/.35) if since < .35 else 0
            x0 = min(max(0, (W*SS-cw)/2 + sx), W*SS-cw); y0 = (H*SS-ch)*.65
            img = img.resize((W, H), Image.Resampling.BILINEAR, box=(x0, y0, x0+cw, y0+ch))
            if since < .1: img = Image.blend(img, Image.new("RGB", (W, H), (170, 20, 30)), .3)
            captions(img, words, t, W, H)
            proc.stdin.write(img.tobytes())
        proc.stdin.close()
        if proc.wait(): raise SystemExit("ffmpeg failed")
    print(f"Rendered {a.out} {W}x{H} {dur:.1f}s")

if __name__ == "__main__":
    main()
