"""Captions jo shabd-dar-shabd aate hain. Hindi aur English dono.
*tara* lagaya shabd sunehra hota hai:  "पहले *मर* *गया* था।" """
import os, json
from cfg import load_config
CAPTION_CFG = load_config("captions")
ZONE_CFG = load_config("safe_zone")
from zaroori import np, cv2, _mod, cairo
from PIL import Image, ImageDraw, ImageFont, features
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fonts')
FH, FL, FK = (os.path.join(D, f) for f in ('khand-hindi.ttf', 'khand-latin.ttf', 'kalam-hindi.ttf'))
RAQM = features.check('raqm')   # Hindi ki matraayein sahi jodne ke liye zaroori
def _b(h): h = h.lstrip('#'); return np.float32([int(h[i:i+2], 16) for i in (4, 2, 0)])
MALAI, SONA = ('#fffdf6', '#f0d3a0'), ('#fff383', '#ffa41a')
def _hindi(t): return any('\u0900' <= c <= '\u097f' for c in t)
def font(t, size, f=None): return ImageFont.truetype(f or (FH if _hindi(t) else FL), int(size), **({'layout_engine': ImageFont.Layout.RAQM} if RAQM else {}))
def _runs(t, size, f=None):
    """jo akshar Hindi font mein nahi (, ? !) wo English font se"""
    if f or not _hindi(t): return [(t, font(t, size, f))]
    out = []
    for c in t:
        k = FL if c in ',?!:;-"\'()%&+./0123456789' or ('a' <= c.lower() <= 'z') else FH
        if out and out[-1][0] == k: out[-1][1] += c
        else: out.append([k, c])
    return [(s, font(s, size, k)) for k, s in out]
_hb = {}
def _mask_hb(t, size, stroke, f, pad):
    """Pillow mein raqm na ho to: harfbuzz akshar jodta hai, cairo unhe kheenchta hai"""
    hb = _mod('uharfbuzz', 'uharfbuzz'); ca = cairo(); out = []; x = 0.
    for s, ft in _runs(t, size, f):
        p = ft.path
        if p not in _hb: face = hb.Face(hb.Blob.from_file_path(p)); _hb[p] = (hb.Font(face), face.upem)
        F, u = _hb[p]; b = hb.Buffer(); b.add_str(s); b.guess_segment_properties(); hb.shape(F, b); k = size/u
        for i, q in zip(b.glyph_infos, b.glyph_positions): out.append((F, i.codepoint, x+q.x_offset*k, q.y_offset*k, k)); x += q.x_advance*k
    w, h = int(x)+2*pad+4, int(size*1.62)+2*pad; S = ca.ImageSurface(ca.FORMAT_A8, w, h); c = ca.Context(S); c.set_line_join(ca.LINE_JOIN_ROUND); base = pad+size*1.06
    for F, g, gx, gy, k in out:
        P = []; d = hb.DrawFuncs(); d.set_move_to_func(lambda X, Y, _: P.append(('m', X, Y))); d.set_line_to_func(lambda X, Y, _: P.append(('l', X, Y))); d.set_quadratic_to_func(lambda A, B, X, Y, _: P.append(('q', A, B, X, Y))); d.set_cubic_to_func(lambda A, B, C, D, X, Y, _: P.append(('c', A, B, C, D, X, Y))); d.set_close_path_func(lambda _: P.append(('z',))); F.draw_glyph(g, d, None); T = lambda X, Y: (pad+gx+X*k, base-gy-Y*k); cur = (0, 0)
        for o in P:
            if o[0] == 'm': cur = o[1:]; c.move_to(*T(*cur))
            elif o[0] == 'l': cur = o[1:]; c.line_to(*T(*cur))
            elif o[0] == 'q': (A, B, X, Y), (a, b) = o[1:], cur; c.curve_to(*T(a+(A-a)*2/3, b+(B-b)*2/3), *T(X+(A-X)*2/3, Y+(B-Y)*2/3), *T(X, Y)); cur = (X, Y)
            elif o[0] == 'c': c.curve_to(*T(*o[1:3]), *T(*o[3:5]), *T(*o[5:7])); cur = o[5:7]
            else: c.close_path()
    if stroke: c.set_line_width(stroke*2); c.stroke_preserve()
    c.fill(); S.flush(); return np.frombuffer(bytes(S.get_data()), np.uint8).reshape(h, S.get_stride())[:, :w].copy(), x
def mask(t, size, stroke=0, f=None, pad=0):
    if not RAQM and _hindi(t): return _mask_hb(t, size, stroke, f, pad)
    rs = _runs(t, size, f); adv = [ft.getlength(s) for s, ft in rs]; w, h = int(sum(adv))+2*pad+4, int(size*1.62)+2*pad; im = Image.new('L', (w, h)); d = ImageDraw.Draw(im); x = pad
    for (s, ft), a in zip(rs, adv): d.text((x, pad+size*1.06), s, 255, ft, stroke_width=int(stroke), anchor='ls'); x += a
    return np.array(im), sum(adv)
def word(t, size, col=MALAI, stroke=.085, glow=None):
    """-> premultiplied BGRA, kinare ka fasla, chaudai"""
    st = size*stroke; p = int(st+size*.26); ink, adv = mask(t, size, 0, None, p); out, _ = mask(t, size, st, None, p); h, w = ink.shape; o = out.astype(np.float32)/255; sh = cv2.GaussianBlur(o, (0, 0), size*.09)*.8
    k = np.clip((np.arange(h, dtype=np.float32)-p-size*.3)/(size*.78), 0, 1)[:, None, None]; c = _b(col[0])*(1-k)+_b(col[1])*k; i = ink.astype(np.float32)[..., None]/255; rgb = np.broadcast_to(c, (h, w, 3))*i; a = np.maximum(o, sh)
    if glow: g = np.clip(cv2.GaussianBlur(cv2.dilate(o, np.ones((3, 3), np.uint8), iterations=int(size*.05)), (0, 0), size*.075)*1.5, 0, 1); rgb = rgb+_b(glow)*(g*(1-o))[..., None]; a = np.maximum(a, g)
    return np.dstack([np.clip(rgb, 0, 255), a*255]).astype(np.uint8), p, adv
def over(dst, s, x, y):
    x, y = int(round(x)), int(round(y)); h, w = s.shape[:2]; x0, y0, x1, y1 = max(0, x), max(0, y), min(dst.shape[1], x+w), min(dst.shape[0], y+h)
    if x1 <= x0 or y1 <= y0: return
    s = s[y0-y:y1-y, x0-x:x1-x]; dst[y0:y1, x0:x1] = cv2.add(cv2.multiply(dst[y0:y1, x0:x1], cv2.merge([255-s[..., 3]]*3), scale=1/255.), s[..., :3])
class Caption:
    def __init__(s, words, W, cy, size=96, end=None, maxw=.88, lead=1.02):
        """words: [(shabd, samay)], samay us shabd ke bolne ka second"""
        s.end = end; s.w = []
        while True:
            gap = size*.25; it = [(t.replace('*', ''), at, t[:1] == '*') for t, at in words]; adv = [mask(t, size)[1] for t, _, _ in it]; rows = [[]]; x = 0
            for i, a in enumerate(adv):
                if rows[-1] and x+gap+a > W*maxw: rows.append([]); x = 0
                x += (gap if rows[-1] else 0)+a; rows[-1].append(i)
            if len(rows) == 2 and len(rows[1]) == 1 and len(rows[0]) > 2: rows[1].insert(0, rows[0].pop())
            if len(rows) <= CAPTION_CFG["max_lines"] or size < 48: break
            size *= .9
        for n, r in enumerate(rows):
            x = W/2-(sum(adv[i] for i in r)+gap*(len(r)-1))/2; y = cy+(n-len(rows)/2)*size*lead
            for i in r: im, p, a = word(it[i][0], size, SONA if it[i][2] else MALAI); s.w.append((im, x-p, y-p, it[i][1])); x += adv[i]+gap
    def draw(s, img, t):
        if s.end is not None and t >= s.end: return img
        for im, x, y, at in s.w:
            q = (t-at)/.2
            if q <= 0: continue
            if q < 1:
                z = .62+(1.1-.62)*q/.55 if q < .55 else 1.1-.1*(q-.55)/.45; h, w = im.shape[:2]; im = cv2.convertScaleAbs(cv2.warpAffine(im, np.float32([[z, 0, w/2*(1-z)], [0, z, h*.55*(1-z)]]), (w, h)), alpha=min(1, q*2.4))
            over(img, im, x, y)
        return img
def from_lines(lines, W, cy, size=96, maxw=.88):
    """samay.json ki lines se saare captions"""
    out = []
    for i, l in enumerate(lines): out.append(Caption([(w['w'], w['t']) for w in l['words']], W, cy, size, min(lines[i+1]['start']-.02, l['end']+.35) if i+1 < len(lines) else l['end']+.6, maxw))
    return out
def taiyaar(r, base, W, cy, size, parts, maxw=.88):
    """reel.json se captions. "timing" ho to awaaz.py ka samay, warna "captions" ki list: [{"text", "t", "step"}]"""
    maxw = min(maxw, 1 - 2*ZONE_CFG["horizontal_padding_fraction"])
    if r.get('timing'): lines = json.load(open(os.path.join(base, r['timing']), encoding='utf-8'))['lines']; d = r.get('awaaz_shuru', 0); lines = [{**l, 'start': l['start']+d, 'end': l['end']+d, 'words': [{'w': w['w'], 't': w['t']+d} for w in l['words']]} for l in lines] if d else lines; return lines, from_lines(lines, W, cy, size, maxw)
    lines = [{'text': c['text'], 'start': c['t'], 'end': c.get('end', c['t']+.23*len(c['text'].split())+.9), 'words': [{'w': w, 't': c['t']+i*c.get('step', .23)} for i, w in enumerate(c['text'].split())]} for c in r.get('captions', [])]; caps = from_lines(lines, W, cy, size, maxw)
    for c, l, q in zip(caps, lines, r.get('captions', [])): c.end = min(next((b for a, b in parts if a <= l['start'] < b), parts[-1][1]), min((m['start'] for m in lines if m['start'] > l['start']), default=1e9), q.get('end', 1e9))-.02      # scene, agla caption ya "end", jo pehle aaye
    return lines, caps
def draw_all(caps, img, t, lines):
    for c, l in zip(caps, lines):
        if l['start']-.05 <= t < (c.end or 1e9): c.draw(img, t)
    return img
_wm = {}
def watermark(img, text, a=.22, left=False, mg=(.04, .035), dark=False):
    """upar daayin taraf halka sa naam; left=True ho to upar baayin taraf series ka naam"""
    k = (text, img.shape[1], left)
    if k not in _wm: m, _ = mask(text, img.shape[1]*(.034 if left else .032), 0, None if left else FL, 4); _wm[k] = m
    m = _wm[k]; g = int(img.shape[1]*mg[0]); x, y = g if left else img.shape[1]-m.shape[1]-g, int(img.shape[0]*mg[1]); p = np.dstack([m]*4)*a
    if dark: p[..., :3] *= .16
    over(img, p.astype(np.uint8), x, y); return img
