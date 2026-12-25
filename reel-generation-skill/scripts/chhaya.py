"""Chhaya: kaagaz ki parchhaiyon wala 2D horror. Cairo se aakaar, OpenCV se roshni aur parat."""
import math, random
from zaroori import np, cv2, cairo as _cairo
cairo = _cairo()

W, H = 720, 1280
S = 1.0

def rgb(h): h = h.lstrip('#'); return tuple(int(h[i:i+2], 16) for i in (0, 2, 4))
def bgr(h): r, g, b = rgb(h); return (b, g, r)
def smooth(x): x = max(0., min(1., x)); return x*x*(3-2*x)
def lerp(a, b, t): return a+(b-a)*t
def ease_out(x): x = max(0., min(1., x)); return 1-(1-x)**3

# ---------- mask ----------
def canvas(w, h):
    s = cairo.ImageSurface(cairo.FORMAT_A8, int(w), int(h)); c = cairo.Context(s)
    c.set_antialias(cairo.ANTIALIAS_BEST); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    c.set_source_rgba(1, 1, 1, 1); return s, c
def arr(s):
    s.flush(); return np.frombuffer(bytes(s.get_data()), np.uint8).reshape(s.get_height(), s.get_stride())[:, :s.get_width()].copy()
def poly(c, pts, close=True):
    c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]
    if close: c.close_path()
def blob(c, pts, k=.5, close=True):
    """Catmull-Rom se naram rekha"""
    n = len(pts); g = (lambda i: pts[i % n]) if close else (lambda i: pts[max(0, min(n-1, i))])
    c.move_to(*pts[0])
    for i in range(n if close else n-1):
        p0, p1, p2, p3 = g(i-1), g(i), g(i+1), g(i+2)
        c.curve_to(p1[0]+(p2[0]-p0[0])*k/3, p1[1]+(p2[1]-p0[1])*k/3, p2[0]-(p3[0]-p1[0])*k/3, p2[1]-(p3[1]-p1[1])*k/3, *p2)
    if close: c.close_path()

# ---------- kaagaz ----------
_rng = np.random.default_rng(7)
def _grain(w, h, seed=1):
    r = np.random.default_rng(seed)
    a = r.normal(0, 1, (h, w)).astype(np.float32)
    f = cv2.GaussianBlur(a, (0, 0), 1.1)*1.6 + cv2.resize(r.normal(0, 1, (h//6+1, w//2+1)).astype(np.float32), (w, h), interpolation=cv2.INTER_CUBIC)*.5 + cv2.resize(r.normal(0, 1, (h//40+2, w//40+2)).astype(np.float32), (w, h), interpolation=cv2.INTER_CUBIC)*.9
    return f
_G = {}
def grain(w, h):
    if (w, h) not in _G: _G[(w, h)] = _grain(w, h)
    return _G[(w, h)]
def shift(m, dx, dy): return cv2.warpAffine(m, np.float32([[1, 0, dx], [0, 1, dy]]), (m.shape[1], m.shape[0]))

def paper(mask, top, bot=None, rim=None, rim_a=.55, light=(0, -1), rim_w=2.2, tex=5.0, shadow=(0, 10, 14, .5), y0=0, y1=None):
    """mask -> premultiplied BGRA parat: rang + kaagaz ka daana + roshni wali kinar + neeche padti parchhai"""
    H_, W_ = mask.shape; bot = bot or top; y1 = y1 or H_; full = np.zeros((H_, W_, 4), np.uint8); bx, by, bw, bh = cv2.boundingRect(mask)
    if not bw: return full
    p = int(4+(max(abs(shadow[0]), abs(shadow[1]))+shadow[2]*3 if shadow else 0)); a0, a1, b0, b1 = max(0, bx-p), min(W_, bx+bw+p), max(0, by-p), min(H_, by+bh+p); mask = mask[b0:b1, a0:a1]; h, w = mask.shape   # sirf utna hissa jitna bana hai
    t = np.clip((np.arange(b0, b1, dtype=np.float32)-y0)/max(1, y1-y0), 0, 1)[:, None, None]
    col = np.float32(bgr(top))*(1-t)+np.float32(bgr(bot))*t
    img = np.broadcast_to(col, (h, w, 3)) + grain(W_, H_)[b0:b1, a0:a1, None]*tex
    if rim:
        e = cv2.subtract(mask, shift(mask, -light[0]*rim_w, -light[1]*rim_w)); e = cv2.GaussianBlur(e, (0, 0), .7)
        img = img + (np.float32(bgr(rim))-img)*(e[..., None].astype(np.float32)/255*rim_a)
    a = mask.astype(np.float32)/255
    out = np.empty((h, w, 4), np.float32); out[..., :3] = np.clip(img, 0, 255)*a[..., None]
    if shadow:
        dx, dy, b, s = shadow; sh = cv2.GaussianBlur(shift(mask, dx, dy), (0, 0), b).astype(np.float32)/255*s
        out[..., 3] = (a+sh*(1-a))*255
    else: out[..., 3] = a*255
    full[b0:b1, a0:a1] = np.clip(out, 0, 255).astype(np.uint8); return full

def over(dst, src, x=0, y=0):
    """premultiplied src ko dst par"""
    x, y = int(round(x)), int(round(y)); h, w = src.shape[:2]; H_, W_ = dst.shape[:2]
    x0, y0, x1, y1 = max(0, x), max(0, y), min(W_, x+w), min(H_, y+h)
    if x1 <= x0 or y1 <= y0: return dst
    s = src[y0-y:y1-y, x0-x:x1-x]; d = dst[y0:y1, x0:x1]
    ia = cv2.merge([255-s[..., 3]]*3)
    dst[y0:y1, x0:x1] = cv2.add(cv2.multiply(d, ia, scale=1/255.), s[..., :3])
    return dst

def stack(d, s):
    """do premultiplied parat ko ek banao"""
    ia = cv2.merge([255-s[..., 3]]*3); return np.dstack([cv2.add(cv2.multiply(d[..., :3], ia, scale=1/255.), s[..., :3]), cv2.add(cv2.multiply(d[..., 3], 255-s[..., 3], scale=1/255.), s[..., 3])])
def moved(src, M, size): return cv2.warpAffine(src, np.float32(M), size, flags=cv2.INTER_LINEAR)
def zoomed(src, s, cx, cy, dx=0, dy=0, size=None):
    size = size or (W, H); return moved(src, [[s, 0, cx-s*cx+dx], [0, s, cy-s*cy+dy]], size)

_GL = {}
def glow(r, color, p=2.2):
    k = (int(r), color, p)
    if k not in _GL:
        n = int(r); y, x = np.mgrid[-n:n+1, -n:n+1].astype(np.float32); d = np.clip(1-np.sqrt(x*x+y*y)/n, 0, 1)**p
        _GL[k] = np.clip(d[..., None]*np.float32(bgr(color)), 0, 255).astype(np.uint8)
    return _GL[k]
def light(dst, x, y, r, color, a=1., p=2.2):
    g = glow(r, color, p); n = int(r); x, y = int(x)-n, int(y)-n; h, w = g.shape[:2]
    x0, y0, x1, y1 = max(0, x), max(0, y), min(dst.shape[1], x+w), min(dst.shape[0], y+h)
    if x1 <= x0 or y1 <= y0: return dst
    s = g[y0-y:y1-y, x0-x:x1-x]; s = cv2.convertScaleAbs(s, alpha=max(0, a)) if a != 1 else s
    d = dst[y0:y1, x0:x1]   # screen blend: rang phatta nahi
    dst[y0:y1, x0:x1] = cv2.bitwise_not(cv2.multiply(cv2.bitwise_not(d), cv2.bitwise_not(s), scale=1/255.)); return dst

def fog_tex(w=1440, h=420, seed=3):
    """dono kinare milte hain, isliye bina jod ke ghoomti hai"""
    r = np.random.default_rng(seed); out = np.zeros((h, w), np.float32); pad = 64
    for k, a in ((9, .6), (18, .3), (40, .16)):
        n = r.normal(0, 1, (max(3, k*h//w+2), k)).astype(np.float32); n = np.concatenate([n[:, -3:], n, n[:, :3]], 1); cell = w/k
        big = cv2.resize(n, (int(round(w+6*cell)), h), interpolation=cv2.INTER_CUBIC); x0 = int(round(3*cell)); out += big[:, x0:x0+w]*a
    out = cv2.GaussianBlur(np.concatenate([out[:, -pad:], out, out[:, :pad]], 1), (0, 0), 9)[:, pad:-pad]; out = np.clip((out-out.min())/(out.max()-out.min())*1.5-.45, 0, 1)
    v = np.sin(np.linspace(0, math.pi, h))[:, None]**1.3; return (out*v).astype(np.float32)
def fog(dst, tex, x, y, color, a):
    w = dst.shape[1]; x = int(x) % tex.shape[1]; t = np.concatenate([tex, tex[:, :w]], 1)[:, x:x+w]
    y = int(y); y0, y1 = max(0, y), min(dst.shape[0], y+t.shape[0])
    if y1 <= y0: return dst
    t = (t[y0-y:y1-y]*a)[..., None]; d = dst[y0:y1].astype(np.float32)
    dst[y0:y1] = (d+(np.float32(bgr(color))-d)*t).astype(np.uint8); return dst

_V = {}
def finish(img, vig=.62, noise=5):
    h, w = img.shape[:2]
    if (h, w) not in _V:
        y, x = np.mgrid[0:h, 0:w].astype(np.float32); d = np.sqrt(((x-w/2)/(w*.72))**2+((y-h/2)/(h*.66))**2)
        v = 1-np.clip(d-.42, 0, 1)**1.5*vig*1.3
        r = np.random.default_rng(5); ns = [cv2.merge([np.clip(r.normal(0, noise, (h, w)), 0, 40).astype(np.uint8)]*3) for _ in range(5)]
        _V[(h, w)] = (np.repeat((np.clip(v, 0, 1)*255).astype(np.uint8)[..., None], 3, 2), ns)
    v, ns = _V[(h, w)]; img = cv2.multiply(img, v, scale=1/255.)
    a, b = random.randrange(5), random.randrange(5)
    return cv2.subtract(cv2.add(img, ns[a]), ns[b])
