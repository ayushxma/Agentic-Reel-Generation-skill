"""chitra.py: 12 lok-kala styles mein kirdaar, jagah aur sajawat. Sab code se bante hain, koi tasveer download nahi.
Naap 1080x1920 ka hai. Rang aur rekha STYLE se aate hain, isliye wahi kirdaar har style mein alag dikhta hai."""
import math, random
from zaroori import np, cv2, cairo as _c
ca = _c(); TAU = 2*math.pi
def rgb(h): h = h.lstrip('#'); return tuple(int(h[i:i+2], 16)/255 for i in (0, 2, 4))
def mel(a, b, t): A, B = rgb(a), rgb(b); return '#%02x%02x%02x' % tuple(int(round((x+(y-x)*t)*255)) for x, y in zip(A, B))
def smooth(x): x = max(0., min(1., x)); return x*x*(3-2*x)
def lerp(a, b, t): return a+(b-a)*t
# ------------------------------------------------------------------ styles
# rang: aasmaan (upar, neeche), door, beech, zameen, patthar, patta, tana, paani, sona, laal, neela, malai, kaala, twacha
def _s(**k): d = dict(line='#1b1008', lw=5., double=False, pat='bindi', border='kamal', tex='kapda', kapda=['#b3261e', '#f2c744', '#1f3a93', '#2e7d4f'], twacha='#e9b27a', glow=0., motion=1.); d.update(k); return d
STYLE = {
 'pattachitra': _s(aas=('#a8231c', '#7b120f'), door='#8e1914', beech='#2e7d4f', zameen='#1f5e3c', patthar='#f2c744', patta='#2e7d4f', tana='#5a2a12', paani='#1f3a93', sona='#f2c744', malai='#f4e9d0', laal='#b3261e', neela='#1f3a93'),
 'madhubani': _s(aas=('#fbeec9', '#f6dfae'), door='#f6c9c0', beech='#2e9b5a', zameen='#f2b632', patthar='#f06292', patta='#2e9b5a', tana='#7a3b12', paani='#2b6cb0', sona='#f2b632', malai='#fff6dc', laal='#d7263d', neela='#2b6cb0', lw=4.4, double=True, pat='rekha', border='machhli', tex='kaagaz', kapda=['#d7263d', '#2b6cb0', '#f2b632', '#2e9b5a'], twacha='#f6c98a'),
 'warli': _s(aas=('#8b4a2b', '#7b3f23'), door='#9a5836', beech='#9a5836', zameen='#6e3a22', patthar='#ffffff', patta='#ffffff', tana='#ffffff', paani='#ffffff', sona='#ffffff', malai='#ffffff', laal='#ffffff', neela='#ffffff', line='#ffffff', lw=4.2, pat='jaali', border='tikon', tex='mitti', kapda=['#ffffff']*4, twacha='#ffffff'),
 'kalighat': _s(aas=('#f1e6cb', '#e9d9b4'), door='#e0cda2', beech='#b9b07a', zameen='#c9b98a', patthar='#d99a3a', patta='#5a7a3a', tana='#6b4423', paani='#7fa0b8', sona='#f2c744', malai='#fbf3df', laal='#c8102e', neela='#2b4cb0', line='#17110c', lw=8.5, pat='dhaari', border='saada', tex='kaagaz', kapda=['#c8102e', '#2b4cb0', '#f2c744', '#4a7a4a'], twacha='#edbd86'),
 'gond': _s(aas=('#16120e', '#241a10'), door='#2b6cb0', beech='#2e9b5a', zameen='#e0661b', patthar='#e0661b', patta='#2e9b5a', tana='#e0661b', paani='#2b6cb0', sona='#f2b632', malai='#ffe9b0', laal='#d1381f', neela='#2b6cb0', line='#f7e2ae', lw=3.2, pat='gond', border='gond', tex='kapda', kapda=['#d1381f', '#f2b632', '#2b6cb0', '#2e9b5a'], twacha='#e8883a'),
 'pahari': _s(aas=('#22346e', '#6d84b8'), door='#8fa7c4', beech='#6e8b3d', zameen='#86a24e', patthar='#fbf4e6', patta='#3f6b34', tana='#5b3d22', paani='#9fc0dc', sona='#d4af37', malai='#fff8ea', laal='#c0392b', neela='#2b3a67', line='#4a2f22', lw=2.8, pat='booti', border='pahari', tex='kaagaz', kapda=['#e7a2a6', '#d4af37', '#2b3a67', '#6e8b3d'], twacha='#f0c9a0'),
 'tanjore': _s(aas=('#8e1b1b', '#5c0f12'), door='#1f5e3a', beech='#1f5e3a', zameen='#7a1518', patthar='#d9ab2c', patta='#1f7a4b', tana='#7a4a12', paani='#1f4f7a', sona='#e3b53a', malai='#fff3cf', laal='#c8102e', neela='#1f3f7a', line='#4a2606', lw=4., pat='nag', border='tanjore', tex='sona', kapda=['#c8102e', '#1f7a4b', '#e3b53a', '#1f3f7a'], twacha='#f3c78f', glow=.35),
 'kathputli': _s(aas=('#7a1420', '#4a0c18'), door='#b6293a', beech='#c98b2b', zameen='#8a5a2b', patthar='#f2b632', patta='#2e9b5a', tana='#6b4423', paani='#2b6cb0', sona='#ffd24a', malai='#fff1d0', laal='#c8102e', neela='#2b4fa8', line='#2b120a', lw=5., pat='gota', border='manch', tex='lakdi', kapda=['#c8102e', '#f2b632', '#2e9b5a', '#e5267a'], twacha='#dd9a5b', motion=1.7),
 'kitaab': _s(aas=('#f1e3c2', '#e4c98f'), door='#c9b48a', beech='#8fa06a', zameen='#d9a93f', patthar='#b5523b', patta='#6f8a4a', tana='#6b4a2f', paani='#3d6e9e', sona='#d9a93f', malai='#fbf2da', laal='#b5523b', neela='#3d6e9e', line='#1c1712', lw=5.6, pat='hatch', border='panel', tex='halftone', kapda=['#b5523b', '#3d6e9e', '#d9a93f', '#6f8a4a'], twacha='#e8b98a'),
 'watercolor': _s(aas=('#dcecf7', '#fdeee0'), door='#c9b6e4', beech='#bde3d0', zameen='#a9d8b8', patthar='#f4b6c2', patta='#9ccfae', tana='#c9a48a', paani='#b8d8f0', sona='#f8d58a', malai='#fffaf0', laal='#f08a9a', neela='#8fb4e0', line='#8f6b78', lw=1.9, pat='none', border='kinara', tex='watercolor', kapda=['#f4a6b4', '#c9b6e4', '#f8d58a', '#9ccfae'], twacha='#f6c79c'),
 'chhaya': _s(aas=('#ffd98a', '#f0a03c'), door='#e08a2c', beech='#c96a1c', zameen='#7a3a10', patthar='#b0401c', patta='#3f7a3a', tana='#4a2208', paani='#2f6f8a', sona='#ffcf4a', malai='#ffeec0', laal='#c42a16', neela='#24607a', line='#1c0e06', lw=6., pat='chhed', border='parda', tex='chhaya', kapda=['#c42a16', '#e39a1c', '#2f7a3f', '#24607a'], twacha='#d98a3a', motion=1.4),
 'andheri': _s(aas=('#0b0d1a', '#2a1f16'), door='#141833', beech='#191c3a', zameen='#1a120c', patthar='#1f2145', patta='#1c2a2c', tana='#1c120c', paani='#16264a', sona='#e2b868', malai='#ffe9b8', laal='#7a2218', neela='#24305f', line='#e2b868', lw=2.4, pat='booti', border='mehraab', tex='roshni', kapda=['#7a2218', '#8a5a1c', '#24305f', '#2a4a3a'], twacha='#c98a52', glow=.8),
}
# ------------------------------------------------------------------ kalam
class Kalam:
    """rangeen canvas. shape(): bharav + design + rekha, sab style ke hisaab se"""
    def __init__(s, w, h, st, z=1.): s.w, s.h, s.st, s.z = int(math.ceil(w*z)), int(math.ceil(h*z)), st, z; s.S = ca.ImageSurface(ca.FORMAT_ARGB32, s.w, s.h); s.c = ca.Context(s.S); s.c.scale(z, z); s.c.set_line_join(ca.LINE_JOIN_ROUND); s.c.set_line_cap(ca.LINE_CAP_ROUND)
    def arr(s): s.S.flush(); return np.frombuffer(bytes(s.S.get_data()), np.uint8).reshape(s.h, s.S.get_stride(), order='C')[:, :s.w*4].reshape(s.h, s.w, 4).copy()   # premultiplied BGRA
    def ink(s, col, a=1.): s.c.set_source_rgba(*rgb(col), a)
    def shape(s, path, fill, lw=1., pat=None, pc=None, line=None, a=1., ps=1.):
        """path(c) rasta banata hai. lw rekha ki motai ka guna, pat design, pc design ka rang"""
        c = s.c; c.new_path(); path(c); P = c.copy_path()
        if fill: s.ink(fill, a); c.fill()
        if pat and s.st['pat'] != 'none': c.save(); c.new_path(); c.append_path(P); c.clip(); s.design(pat if pat != 1 else s.st['pat'], pc or s.st['malai'], P, ps); c.restore()
        s.rekha(P, lw, line, fill)
    def rekha(s, P, lw=1., line=None, fill=None):
        L = line or s.st['line']
        if not L or lw <= 0 or not s.st['lw']: return
        c = s.c; w = s.st['lw']*lw; c.new_path(); c.append_path(P); s.ink(L)
        if s.st['double'] and lw >= .8: c.set_line_width(w*2.3); c.stroke_preserve(); s.ink(s.st['malai'] if fill is None else mel(fill, '#ffffff', .72)); c.set_line_width(w*.85); c.stroke()
        else: c.set_line_width(w); c.stroke()
    def milap(s, paths, fill, lw=1., line=None):
        """kai hisson ko ek aakar ki tarah: pehle sabki rekha, phir sabka rang"""
        c = s.c; L = line or s.st['line']
        if L and s.st['lw']: s.ink(L); [(c.new_path(), p(c), c.set_line_width(s.st['lw']*2*lw), c.stroke()) for p in paths]
        s.ink(fill); [(c.new_path(), p(c), c.fill()) for p in paths]
    def lakeer(s, pts, col, w, close=False, a=1.): c = s.c; c.new_path(); c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]; c.close_path() if close else None; s.ink(col, a); c.set_line_width(w); c.stroke()
    def gol(s, x, y, r, col, a=1.): s.c.new_path(); s.c.arc(x, y, r, 0, TAU); s.ink(col, a); s.c.fill()
    def design(s, kind, col, P, ps=1.):
        c = s.c; x0, y0, x1, y1 = c.clip_extents(); r = random.Random(int(x0*3+y0*7)); s.ink(col); g = 26*ps
        X = lambda st, off=0.: [x0-st+off+i*st for i in range(int((x1-x0)/st)+4)]
        if kind == 'bindi':
            for j, y in enumerate(X(g*.86) if 0 else [y0+i*g*.86 for i in range(int((y1-y0)/(g*.86))+2)]):
                for x in X(g, g/2*(j % 2)): c.new_sub_path(); c.arc(x, y, 3.1*ps, 0, TAU)
            c.fill()
        elif kind in ('rekha', 'hatch', 'dhaari'):
            ang = {'rekha': .9, 'hatch': .75, 'dhaari': 0}[kind]; w = {'rekha': 2.2, 'hatch': 2.4, 'dhaari': 5}[kind]*ps; d = {'rekha': 9, 'hatch': 12, 'dhaari': 34}[kind]*ps; H = y1-y0; c.set_line_width(w); s.ink(s.st['line'] if kind == 'hatch' else col, .5 if kind == 'hatch' else .95); lim = x0+(x1-x0)*(.46 if kind == 'hatch' else 9); x = x0-H*ang
            while x < min(x1, lim)+(0 if kind == 'hatch' else 0): c.move_to(x+H*ang, y0); c.line_to(x, y1); x += d
            c.stroke()
        elif kind == 'gond':
            c.set_line_width(3*ps); y = y0
            while y < y1+8:
                x = x0-r.random()*9
                while x < x1: c.move_to(x, y+3*math.sin(x*.05)); c.line_to(x+6*ps, y+3*math.sin(x*.05)); x += 12*ps
                y += 11*ps
            c.stroke()
        elif kind in ('booti', 'nag', 'gota', 'chhed', 'jaali'):
            q = {'booti': 46, 'nag': 40, 'gota': 44, 'chhed': 34, 'jaali': 18}[kind]*ps
            if kind == 'jaali':
                c.set_line_width(2.*ps); H = y1-y0
                for d in (1, -1): x = x0-H; [(c.move_to(x+i*q, y0 if d > 0 else y1), c.line_to(x+i*q+H, y1 if d > 0 else y0)) for i in range(int((x1-x0+2*H)/q)+1)]
                c.stroke(); return
            for j in range(int((y1-y0)/(q*.8))+2):
                y = y0+j*q*.8
                for x in X(q, q/2*(j % 2)):
                    if kind == 'booti': s.ink(col, .85); [(c.new_sub_path(), c.arc(x+4.6*ps*math.cos(k*TAU/5), y+4.6*ps*math.sin(k*TAU/5), 2.6*ps, 0, TAU)) for k in range(5)]; c.fill()
                    elif kind == 'nag': c.new_path(); c.arc(x, y, 6*ps, 0, TAU); s.ink(s.st['sona']); c.fill(); c.arc(x, y, 3.2*ps, 0, TAU); s.ink(s.st['malai']); c.fill()
                    elif kind == 'gota': c.new_path(); c.move_to(x, y-8*ps); c.line_to(x+6*ps, y); c.line_to(x, y+8*ps); c.line_to(x-6*ps, y); c.close_path(); s.ink(s.st['sona']); c.fill()
                    else: c.new_path(); c.arc(x, y, (3.6 if (j+int(x)) % 3 else 5.4)*ps, 0, TAU); s.ink('#fff2c4', .92); c.fill()
def over(dst, src, x=0, y=0):
    x, y = int(round(x)), int(round(y)); h, w = src.shape[:2]; H, W = dst.shape[:2]; x0, y0, x1, y1 = max(0, x), max(0, y), min(W, x+w), min(H, y+h)
    if x1 <= x0 or y1 <= y0: return dst
    s = src[y0-y:y1-y, x0-x:x1-x]; d = dst[y0:y1, x0:x1]; dst[y0:y1, x0:x1] = cv2.add(cv2.multiply(d, cv2.cvtColor(255-s[..., 3], cv2.COLOR_GRAY2BGR), scale=1/255.), s[..., :3]); return dst
# ------------------------------------------------------------------ kirdaar
def ang2(ax, ay, bx, by, l1, l2, side):
    dx, dy = bx-ax, by-ay; d = max(1e-3, min(math.hypot(dx, dy), l1+l2-.5)); a = math.atan2(dy, dx); k = math.acos(max(-1, min(1, (l1*l1+d*d-l2*l2)/(2*l1*d)))); return ax+l1*math.cos(a+side*k), ay+l1*math.sin(a+side*k)
def kohni(sh, h, side, l1=94, l2=92, g=1.6):
    """do mein se wo kohni jo baahar aur neeche ho"""
    return max((ang2(*sh, *h, l1, l2, d) for d in (1, -1)), key=lambda e: side*e[0]+g*e[1])
def baanh(c, a, b, ra, rb):
    n = math.atan2(b[1]-a[1], b[0]-a[0])+math.pi/2; c.move_to(a[0]+ra*math.cos(n), a[1]+ra*math.sin(n)); c.arc(a[0], a[1], ra, n, n+math.pi); c.line_to(b[0]-rb*math.cos(n), b[1]-rb*math.sin(n)); c.arc(b[0], b[1], rb, n+math.pi, n+TAU); c.close_path()
KAUN = {   # sir, kapda, twacha, khaas
 'raja': dict(sir='mukut', tan='sash', munchh=1, gehne=1), 'rani': dict(sir='mukut2', stree=1, gehne=1), 'dev': dict(sir='mukut', tan='sash', gehne=1, prabha=1, twacha='#4f86cf', haath4=1), 'devi': dict(sir='mukut', stree=1, gehne=1, prabha=1, haath4=1),
 'rishi': dict(sir='jata', tan='sash', daadhi='#f3ece0', kapda='#e8731f', mala=1), 'gwala': dict(sir='mor', tan='sash', gehne=1, twacha='#4f86cf', kapda='#f2c02e'), 'yoddha': dict(sir='pagdi', tan='kavach', munchh=1), 'vanar': dict(sir='mukut', tan='sash', vanar=1, twacha='#e8752a', gehne=1, poonchh=1),
 'asur': dict(sir='seeng', tan='sash', munchh=2, daant=1, twacha='#6b8f4e', gehne=1), 'stree': dict(sir='odhni', stree=1), 'bhakt': dict(sir='shikha', tan='sash', tilak=1), 'balak': dict(sir='baal', tan='sash', bachcha=1)}
POSE = {   # (saamne ka haath x, y, mudra), (doosra haath x, y, mudra)
 'khada': ((86, 4, 'khula'), (-86, 4, 'khula')), 'namaste': ((14, -92, 'jude'), (2, -92, 'jude')), 'ashirwad': ((136, -180, 'hatheli'), (-78, -4, 'khula')), 'ishara': ((188, -164, 'ishara'), (-74, 0, 'khula')), 'haath_upar': ((116, -318, 'hatheli'), (-116, -318, 'hatheli')),
 'bansuri': ((142, -214, 'mutthi'), (100, -214, 'mutthi')), 'dhanush': ((186, -170, 'mutthi'), (-34, -176, 'mutthi')), 'gada': ((112, -86, 'mutthi'), (-84, 0, 'khula')), 'soch': ((52, -196, 'mutthi'), (30, -60, 'khula')), 'kamar': ((60, -26, 'mutthi'), (-60, -26, 'mutthi')), 'deta': ((150, -96, 'khula'), (-76, 0, 'khula'))}
class Kirdaar:
    """naam KAUN mein se. rang = {'twacha','kapda','kapda2'} se apna rang do"""
    CX, CY, WW, HH = 330, 560, 660, 900      # hip ka bindu aur dabba
    def __init__(s, naam, st, z, i=0, rang=None, haath=None):
        if naam not in KAUN: raise SystemExit(f'"{naam}" naam ka kirdaar nahi hai. Ye hain: '+', '.join(KAUN))
        s.k = k = KAUN[naam]; s.naam, s.st, s.z, s.i = naam, st, z, i; r = rang or {}; K = st['kapda']; one = st['pat'] == 'jaali'
        s.twacha = r.get('twacha') or (st['twacha'] if one else k.get('twacha', st['twacha'])); s.k1 = r.get('kapda') or (K[i % 4] if one or 'kapda' not in k else k['kapda']); s.k2 = r.get('kapda2') or K[(i+1) % 4 if K[(i+1) % 4] != s.k1 else (i+2) % 4]; s.baal = r.get('baal') or ('#ffffff' if one else '#1a120e'); s.haath = haath
        if st['tex'] == 'watercolor': s.baal = r.get('baal') or '#6b5560'; s.twacha = mel(s.twacha, '#ffffff', .42) if 'twacha' in k else s.twacha; s.k1 = mel(s.k1, '#ffffff', .35) if 'kapda' in k else s.k1
        if st['tex'] == 'roshni': s.twacha = mel(s.twacha, '#2a1a14', .42); s.k1 = mel(s.k1, '#1a1220', .25)
    def frame(s, t, pose='khada', p0=None, q=1., bole=0., baitha=False, jhuk=0.):
        """-> premultiplied tasveer. q: purane pose p0 se naye pose tak 0-1"""
        st, k = s.st, s.k; B = Kalam(s.WW, s.HH, st, s.z); c = B.c; m = st['motion']; br = math.sin(t*1.9+s.i)*2.2; jh = math.sin(t*1.1+s.i*2)*.02*m; a, b = POSE[pose], POSE[p0 or pose]; q = smooth(q)
        if m > 1.5: jh = round(math.sin(t*2.6+s.i)*3)/3*.05     # kathputli ke jhatke
        H = [(lerp(b[j][0], a[j][0], q)+math.sin(t*1.5+j*2+s.i)*3*m, lerp(b[j][1], a[j][1], q)+math.sin(t*1.9+j+s.i)*3.4*m, a[j][2] if q > .5 else b[j][2]) for j in (0, 1)]
        if m > 1.5: H = [(x+round(math.sin(t*5+j*2)*2)*4, y+round(math.cos(t*4.3+j)*2)*4, u) for j, (x, y, u) in enumerate(H)]
        c.translate(s.CX, s.CY); sc = .78 if k.get('bachcha') else 1.; c.scale(sc, sc)
        if st['pat'] == 'jaali': s.warli(B, t, H, baitha); return B.arr()
        if k.get('poonchh'): w = math.sin(t*1.7)*12; P = lambda c: (c.move_to(-20, 10), c.curve_to(-150, 60, -190+w, -60, -150+w, -170), c.curve_to(-138+w, -214, -196+w, -232, -208+w, -196)); c.new_path(); P(c); B.ink(st['line'] or s.twacha); c.set_line_width(24+st['lw']*2); c.stroke(); P(c); B.ink(s.twacha); c.set_line_width(24); c.stroke()
        if k.get('prabha'): s.prabha(B, t)
        if k['sir'] == 'odhni': s.odhni_peeche(B, t)
        s.neeche(B, t, baitha); c.save(); c.translate(0, br*.4); c.rotate(jh+jhuk)
        if k.get('haath4'): [s.haath_banao(B, (sx*52, -152), (sx*150+math.sin(t+sx)*4, -236+math.cos(t*1.2+sx)*4), 'mutthi', sx, ch) for sx, ch in ((-1, 'kamal'), (1, 'chakra' if not k.get('stree') else 'trishul'))]
        s.haath_banao(B, (-54, -154+br*.3), H[1][:2], H[1][2], -1, None if pose != 'dhanush' else 'teer', H[0]); s.dhad(B, t, br)
        c.save(); c.translate(4, -196+br*.6); c.rotate(jh*1.2+math.sin(t*.8+s.i)*.02-jhuk*.4); s.sir(B, t, bole); c.restore()
        if pose == 'bansuri' and q > .5: c.save(); c.translate(84, -224+br*.6); c.rotate(-.05); B.shape(lambda c: c.rectangle(-6, -7, 146, 14), '#b9772f' if st['tex'] != 'sona' else st['sona'], .7); [B.gol(28+i*22, 0, 3, '#3a1d0a') for i in range(5)]; c.restore()
        s.haath_banao(B, (54, -154+br*.3), H[0][:2], H[0][2], 1, s.haath or {'dhanush': 'dhanush', 'gada': 'gada'}.get(pose), H[1]); c.restore()
        s.dhaage = [(H[0][0]*sc, (H[0][1]-8)*sc), (H[1][0]*sc, (H[1][1]-8)*sc), (4*sc, (-450 if 'mukut' in k['sir'] else -400)*sc)]
        return B.arr()
    # -- hisse
    def prabha(s, B, t):
        st, c = s.st, B.c; c.save(); c.translate(6, -262); c.rotate(t*.12); B.gol(0, 0, 128, st['sona'], .95 if st['tex'] != 'roshni' else .25); B.gol(0, 0, 112, st['laal'] if st['tex'] != 'roshni' else '#3a2210', 1); n = 22
        for i in range(n): c.save(); c.rotate(i*TAU/n); B.shape(lambda c: (c.move_to(-9, -110), c.curve_to(-10, -128, -4, -138, 0, -150), c.curve_to(4, -138, 10, -128, 9, -110), c.close_path()), st['sona'], .55); c.restore()
        [B.gol(100*math.cos(i*TAU/28), 100*math.sin(i*TAU/28), 4, st['malai']) for i in range(28)]; c.restore()
    def neeche(s, B, t, baitha):
        st, k, c = s.st, s.k, B.c; w = math.sin(t*1.3+s.i)*4; T = st['sona']
        if baitha:
            B.shape(lambda c: (c.move_to(-44, -20), c.curve_to(-120, -6, -178, 34, -168, 74), c.curve_to(-160, 104, -60, 98, 0, 92), c.curve_to(60, 98, 160, 104, 168, 74), c.curve_to(178, 34, 120, -6, 44, -20), c.close_path()), s.k1, 1, 1); [B.lakeer([(sx*30, 0), (sx*92, 30), (sx*150, 66)], st['line'] or mel(s.k1, '#000000', .25), 2.4, a=.7) for sx in (-1, 1)]
            B.milap([lambda c: (c.move_to(-86, 70), c.curve_to(-60, 50, -10, 60, 10, 80), c.curve_to(-20, 96, -70, 94, -86, 70)), lambda c: (c.move_to(86, 66), c.curve_to(60, 44, 10, 54, -12, 74), c.curve_to(20, 92, 72, 90, 86, 66))], s.twacha, .8); return
        if st['motion'] > 1.5 or k.get('stree'):
            f = 1.1 if k.get('stree') else 1.; P = lambda c: (c.move_to(-42, -24), c.curve_to(-76*f, 60, -104*f+w, 180, -116*f+w, 272), *[c.curve_to(-116*f+w+i*232*f/6+12, 292, -116*f+w+i*232*f/6+26, 292, -116*f+w+(i+1)*232*f/6, 272) for i in range(6)], c.curve_to(104*f+w, 180, 76*f, 60, 42, -24), c.close_path())
            if st['motion'] <= 1.5: B.milap([lambda c, x=x: (c.move_to(x-20, 284), c.curve_to(x-10, 268, x+16, 270, x+36, 292), c.line_to(x-20, 296), c.close_path()) for x in (-34, 30)], s.twacha, .8)
            B.shape(P, s.k1, 1, 1); c.save(); c.new_path(); P(c); c.clip(); B.shape(lambda c: c.rectangle(-150, 226, 300, 26), T, .5); B.shape(lambda c: c.rectangle(-150, 262, 300, 40), s.k2, .5, 1, ps=.7); [B.lakeer([(x*.42, -10), (x*.8, 110), (x+w, 224)], st['line'] or mel(s.k1, '#000000', .2), 2.2, a=.45) for x in (-78, -40, 0, 40, 78)]; c.restore(); return
        for x, d in ((-40, -1), (38, 1)): B.milap([lambda c: baanh(c, (x, 200), (x+2, 268), 17, 13), lambda c: (c.move_to(x-14, 262), c.curve_to(x+10, 256, x+34, 272, x+46, 286), c.curve_to(x+44, 296, x, 296, x-16, 292), c.close_path())], s.twacha, .85); B.shape(lambda c: c.rectangle(x-17, 246, 37, 11), T, .5) if k.get('gehne') else None
        for d in (-1, 1): B.shape(lambda c: (c.move_to(d*4, -22), c.line_to(d*46, -24), c.curve_to(d*88, 60, d*78+w, 150, d*70+w, 234), c.curve_to(d*50, 246, d*24, 244, d*12, 236), c.curve_to(d*12, 160, d*4, 90, 0, 40), c.close_path()), s.k1, 1, 1)
        B.shape(lambda c: (c.move_to(-20, -20), c.line_to(20, -20), c.curve_to(26, 60, 34+w, 150, 38+w, 214), c.line_to(18+w, 226), c.line_to(6+w, 212), c.line_to(-8+w, 226), c.line_to(-34+w, 212), c.curve_to(-28, 150, -24, 60, -20, -20), c.close_path()), s.k2, .9, None); [B.lakeer([(x*.5, -14), (x*.8, 100), (x+w, 210)], st['line'] or mel(s.k2, '#000000', .25), 2.4, a=.6) for x in (-20, 0, 20)]
    def dhad(s, B, t, br):
        st, k, c = s.st, s.k, B.c; T = st['sona']; col = s.k2 if k.get('stree') else mel(s.k1, '#3a3a3a', .1) if k.get('tan') == 'kavach' else s.twacha
        B.milap([lambda c: (c.move_to(-17, -160), c.line_to(-15, -206), c.line_to(19, -206), c.line_to(19, -160), c.close_path())], s.twacha, .9)
        P = lambda c: (c.move_to(-20, -176), c.curve_to(-50, -176, -72, -164, -70, -138), c.curve_to(-62, -100, -48, -70, -44, -16), c.line_to(44, -16), c.curve_to(48, -70, 62, -100, 70, -138), c.curve_to(72, -164, 50, -176, 22, -176), c.curve_to(10, -166, -10, -166, -20, -176), c.close_path()); B.shape(P, col, 1, 1 if k.get('stree') or k.get('tan') == 'kavach' else None, ps=.8)
        if not k.get('stree') and k.get('tan') != 'kavach': B.lakeer([(-30, -112), (-8, -104)], st['line'] or mel(s.twacha, '#7a3a20', .4), 2.6, a=.7); B.lakeer([(30, -112), (10, -104)], st['line'] or mel(s.twacha, '#7a3a20', .4), 2.6, a=.7); B.gol(0, -44, 3.4, st['line'] or '#a86a4a')
        w = math.sin(t*1.5+s.i)*5
        if k.get('tan') == 'sash' or k.get('stree'):
            C = s.k2 if not k.get('stree') else s.k1; B.shape(lambda c: (c.move_to(-66, -168), c.curve_to(-30, -130, 20, -70, 50, -22), c.line_to(30, -14), c.curve_to(0, -60, -50, -110, -76, -142), c.close_path()), C, .85, None); B.shape(lambda c: (c.move_to(-64, -166), c.curve_to(-104, -120, -112+w, -40, -98+w, 40), c.line_to(-74+w, 52), c.curve_to(-88+w, -30, -80, -96, -56, -132), c.close_path()), C, .85, 1, ps=.7)
        B.shape(lambda c: c.rectangle(-48, -30, 96, 24), T, .8, None); [B.gol(-36+i*18, -18, 4.6, [st['laal'], st['neela']][i % 2]) for i in range(5)]
        if k.get('gehne') or k.get('stree'):
            for R, y, r in ((34, -166, 4.6), (52, -164, 5.2)): [B.gol(1+R*math.cos(a), y+R*1.05*math.sin(a), r, T) for a in [math.pi*(.1+.8*i/10) for i in range(11)]]
            B.shape(lambda c: (c.move_to(1, -118), c.line_to(15, -100), c.line_to(1, -80), c.line_to(-13, -100), c.close_path()), st['laal'], .6)
        if k.get('mala'): [B.gol(1+44*math.cos(a), -168+72*math.sin(a), 5.6, '#7a3b16' if st['tex'] != 'roshni' else st['sona']) for a in [math.pi*i/14 for i in range(15)]]
    def haath_banao(s, B, sh, h, mudra, side, cheez, aur=None):
        st, k, c = s.st, s.k, B.c; e = kohni(sh, h, side, g=.4 if cheez == 'teer' else 1.6); T = st['sona']; hx, hy = h; n = math.atan2(hy-e[1], hx-e[0]); u, v = math.cos(n), math.sin(n)
        if cheez and cheez not in ('dhanush', 'teer'): s.cheez(B, cheez, hx, hy)
        P = [lambda c: baanh(c, sh, e, 21, 15), lambda c: baanh(c, e, h, 15.5, 10.5)]
        if mudra == 'hatheli': P += [lambda c: (c.new_sub_path(), c.arc(hx, hy-10, 17, 0, TAU))]+[lambda c, i=i: baanh(c, (hx-11+i*7.6, hy-20), (hx-15+i*10, hy-[42, 50, 49, 40][i]), 5, 4.2) for i in range(4)]+[lambda c: baanh(c, (hx+side*-12, hy-6), (hx+side*-26, hy-20), 5.4, 4.4)]
        elif mudra == 'ishara': P += [lambda c: (c.new_sub_path(), c.arc(hx+u*8, hy+v*8, 14.5, 0, TAU)), lambda c: baanh(c, (hx+u*14, hy+v*14-5), (hx+u*46, hy+v*46-6), 5.4, 4), lambda c: baanh(c, (hx+u*8, hy+v*8-8), (hx+u*18, hy+v*18-20), 5, 4)]
        elif mudra == 'jude': P += [lambda c: (c.move_to(hx-13, hy+14), c.curve_to(hx-18, hy-14, hx-6, hy-40, hx+2, hy-50), c.curve_to(hx+12, hy-38, hx+18, hy-12, hx+12, hy+14), c.close_path())]
        elif mudra == 'mutthi': P += [lambda c: (c.new_sub_path(), c.arc(hx+u*7, hy+v*7, 16, 0, TAU))]
        else: P += [lambda c: baanh(c, (hx+u*4, hy+v*4), (hx+u*26, hy+v*26), 11.5, 6), lambda c: baanh(c, (hx+u*4, hy+v*4), (hx+u*14-v*side*13, hy+v*14+u*side*13), 6, 4.4)]
        B.milap(P, s.twacha, .9)
        if mudra == 'mutthi': [B.lakeer([(hx+u*7+a-6, hy+v*7-9), (hx+u*7+a-6, hy+v*7+7)], st['line'] or mel(s.twacha, '#5a2a18', .4), 1.8, a=.7) for a in (0, 6, 12)]
        if k.get('gehne') or k.get('stree') or k.get('tan') == 'kavach':
            for (x, y), (x2, y2), f, r in ((sh, e, .5, 19), (e, h, .82, 12.5)): m = math.atan2(y2-y, x2-x); q, w = lerp(x, x2, f), lerp(y, y2, f); c.save(); c.translate(q, w); c.rotate(m); B.shape(lambda c: c.rectangle(-5.5, -r-1, 11, 2*r+2), T, .55); c.restore()
        if cheez == 'dhanush': s.dhanush(B, hx+u*7, hy+v*7, aur)
    def cheez(s, B, ch, x, y):
        st, c = s.st, B.c; T = st['sona']; W_ = '#7a4a1e' if st['tex'] != 'roshni' else st['sona']; c.save(); c.translate(x, y)
        if ch == 'kamal': B.lakeer([(0, 10), (3, 46)], st['patta'], 6); c.translate(0, -34); kamal(B, 0, 0, 34)
        elif ch == 'chakra': c.translate(0, -44); [B.shape(lambda c, r=r: (c.new_sub_path(), c.arc(0, 0, r, 0, TAU)), f, .7) for r, f in ((38, T), (27, st['laal']), (9, T))]; [B.shape(lambda c, a=i*TAU/12: (c.move_to(38*math.cos(a-.1), 38*math.sin(a-.1)), c.line_to(49*math.cos(a), 49*math.sin(a)), c.line_to(38*math.cos(a+.1), 38*math.sin(a+.1))), T, .5) for i in range(12)]
        elif ch == 'trishul': B.shape(lambda c: c.rectangle(-5, -120, 10, 330), W_, .7); B.shape(lambda c: (c.move_to(0, -206), c.line_to(9, -176), c.line_to(6, -132), c.curve_to(30, -134, 34, -160, 32, -184), c.line_to(44, -164), c.curve_to(46, -120, 24, -112, 0, -112), c.curve_to(-24, -112, -46, -120, -44, -164), c.line_to(-32, -184), c.curve_to(-34, -160, -30, -134, -6, -132), c.line_to(-9, -176), c.close_path()), T, .8)
        elif ch == 'gada': c.rotate(.34); B.shape(lambda c: c.rectangle(-7, -176, 14, 214), T, .8); B.shape(lambda c: (c.new_sub_path(), c.arc(0, -214, 47, 0, TAU)), T, 1, None); [B.shape(lambda c, i=i: (c.move_to(0, -261), c.curve_to(i*30, -240, i*30, -190, 0, -167)), None, .5) for i in (-1.6, -.7, .7, 1.6)]; B.shape(lambda c: (c.move_to(-9, -259), c.line_to(0, -284), c.line_to(9, -259)), T, .7); B.gol(0, 42, 11, T)
        elif ch == 'diya': c.translate(0, -22); diya(B, 0, 0, .9, 0)
        elif ch == 'talwar': c.rotate(.5); B.shape(lambda c: (c.move_to(-7, -10), c.curve_to(-14, -110, 4, -190, 40, -230), c.curve_to(26, -160, 14, -90, 9, -10), c.close_path()), '#dfe3ea' if st['tex'] != 'roshni' else st['malai'], .8); B.shape(lambda c: c.rectangle(-26, -14, 52, 11), T, .7); B.shape(lambda c: c.rectangle(-6, -4, 12, 34), T, .7)
        elif ch == 'kalash': c.translate(0, -30); B.shape(lambda c: (c.move_to(-16, -26), c.curve_to(-44, -4, -34, 34, 0, 36), c.curve_to(34, 34, 44, -4, 16, -26), c.close_path()), T, .8); B.shape(lambda c: c.rectangle(-22, -36, 44, 12), T, .7)
        elif ch == 'pustak': c.translate(0, -16); B.shape(lambda c: c.rectangle(-50, -18, 100, 32), st['malai'], .7); [B.lakeer([(-40, -10+i*9), (40, -10+i*9)], st['line'] or '#a08060', 1.8, a=.7) for i in range(3)]; B.shape(lambda c: c.rectangle(-54, -24, 108, 7), st['laal'], .5); B.shape(lambda c: c.rectangle(-54, 13, 108, 7), st['laal'], .5)
        elif ch == 'lathi': B.shape(lambda c: c.rectangle(-6, -150, 12, 420), W_, .8)
        else: raise SystemExit(f'"{ch}" cheez haath mein nahi aati. Ye hain: kamal, chakra, trishul, gada, diya, talwar, kalash, pustak, lathi')
        c.restore()
    def dhanush(s, B, x, y, aur):
        T = s.st['sona']; c = B.c; sx, sy = (aur[0], aur[1]) if aur else (x-60, y); B.lakeer([(x-34, y-170), (sx+8, sy), (x-34, y+170)], s.st['malai'], 2.6); P = lambda c: (c.move_to(x-34, y-172), c.curve_to(x+6, y-120, x+20, y-50, x, y), c.curve_to(x+20, y+50, x+6, y+120, x-34, y+172)); c.new_path(); P(c); B.ink(s.st['line'] or '#6b3a12'); c.set_line_width(13+s.st['lw']); c.stroke(); P(c); B.ink(T); c.set_line_width(12); c.stroke()
        B.lakeer([(sx+4, sy), (x+66, y-4)], s.st['line'] or '#6b3a12', 5); B.shape(lambda c: (c.move_to(x+92, y-6), c.line_to(x+62, y-17), c.line_to(x+68, y-5), c.line_to(x+62, y+8), c.close_path()), T, .5)
    def odhni_peeche(s, B, t): w = math.sin(t*1.4+s.i)*7; B.shape(lambda c: (c.move_to(10, -336), c.curve_to(-70, -340, -92, -270, -86, -200), c.curve_to(-104, -120, -130+w, 20, -118+w, 150), c.line_to(-60+w, 170), c.curve_to(-60, 40, -40, -80, -20, -170), c.close_path()), s.k2, .95, 1, ps=.9)
    def sir(s, B, t, bole):
        st, k, c = s.st, s.k, B.c; T = st['sona']; L = st['line'] or mel(s.twacha, '#5a2a18', .55); bl = (t*.43+s.i*.37) % 1.; jhap = 1-smooth(1-abs(bl-.5)/.022) if abs(bl-.5) < .022 else 1.; W_ = '#ffffff' if st['tex'] != 'roshni' else '#ffe9b8'
        if k['sir'] in ('mukut', 'mukut2', 'mor', 'baal', 'shikha', 'pagdi', 'seeng') or k.get('stree'): long_ = k.get('stree') or k['sir'] in ('mor', 'mukut'); B.shape(lambda c: (c.move_to(26, -132), c.curve_to(-40, -146, -78, -110, -70, -52), *((c.curve_to(-76, -10, -84, 30, -74, 62), c.curve_to(-50, 70, -34, 40, -22, 4)) if long_ else (c.curve_to(-66, -22, -44, 2, -20, 4),)), c.close_path()), s.baal, .8)
        if k.get('vanar'):
            B.shape(lambda c: (c.move_to(-20, 10), c.curve_to(-60, -40, -58, -118, 2, -124), c.curve_to(34, -126, 52, -108, 50, -84), c.curve_to(60, -74, 84, -66, 88, -44), c.curve_to(90, -18, 66, 0, 40, 4), c.curve_to(24, 8, 10, 4, 6, -2), c.line_to(10, 12), c.close_path()), s.twacha, 1); B.shape(lambda c: (c.move_to(48, -74), c.curve_to(70, -70, 86, -60, 86, -42), c.curve_to(86, -18, 60, -4, 42, -2), c.curve_to(26, -20, 28, -56, 48, -74), c.close_path()), mel(s.twacha, '#ffe6c0', .55), .7); B.shape(lambda c: (c.move_to(74, -62), c.curve_to(84, -60, 90, -54, 84, -48), c.curve_to(76, -46, 70, -52, 74, -62), c.close_path()), mel(s.twacha, '#3a1408', .7), 0)
            B.lakeer([(50, -26), (64, -23), (80, -30)], L, 3)
        else: B.shape(lambda c: (c.move_to(-20, 10), c.curve_to(-58, -40, -56, -118, 4, -126), c.curve_to(40, -128, 58, -108, 55, -84), c.curve_to(56, -76, 62, -68, 78, -54), c.curve_to(82, -46, 68, -42, 60, -42), c.curve_to(64, -38, 71, -34, 67, -29), c.line_to(58, -27), c.curve_to(69, -25, 67, -17, 58, -16), c.curve_to(63, -8, 58, 4, 40, 6), c.curve_to(24, 8, 12, 2, 6, -4), c.line_to(12, 12), c.close_path()), s.twacha, 1)
        if bole > .06 and not k.get('vanar'): B.shape(lambda c: (c.move_to(44, -28), c.curve_to(54, -30-4*bole, 64, -30, 67, -29), c.curve_to(66, -26+13*bole, 52, -24+14*bole, 44, -28), c.close_path()), '#5a0f12', .4)
        elif not k.get('vanar'): B.lakeer([(46, -29), (58, -27)], L, 2.8); B.shape(lambda c: (c.move_to(52, -30), c.curve_to(60, -38, 70, -34, 67, -29), c.curve_to(68, -20, 62, -16, 54, -26), c.close_path()), mel(st['laal'], s.twacha, .25), .35)
        ey = -72; h = jhap*(1.25 if k.get('daant') else 1.)
        if h > .15: B.shape(lambda c: (c.move_to(6, ey+3), c.curve_to(16, ey-16*h, 42, ey-17*h, 55, ey-3), c.curve_to(42, ey+12*h, 18, ey+13*h, 6, ey+3), c.close_path()), W_, .62); c.save(); c.new_path(); c.move_to(6, ey+3); c.curve_to(16, ey-16*h, 42, ey-17*h, 55, ey-3); c.curve_to(42, ey+12*h, 18, ey+13*h, 6, ey+3); c.clip(); px = 33+math.sin(t*.7+s.i)*3; B.gol(px, ey-2, 9.4, '#1a0f0a' if not k.get('daant') else '#b3140a'); B.gol(px, ey-2, 4, '#000000') if k.get('daant') else B.gol(px+3, ey-5, 2.6, '#ffffff'); c.restore()
        else: B.lakeer([(6, ey+3), (30, ey+6), (55, ey-2)], L, 4)
        B.lakeer([(8, ey+3), (-8, ey+8)], L, 3.6); c.new_path(); c.move_to(4, ey-20); c.curve_to(18, ey-37, 40, ey-36, 56, ey-(20 if not k.get('daant') else 10)); B.ink(L); c.set_line_width(5.4 if not k.get('daant') else 9); c.stroke()
        B.milap([lambda c: (c.save(), c.translate(-16, -60), c.scale(11, 17), c.new_sub_path(), c.arc(0, 0, 1, 0, TAU), c.restore())], s.twacha, .6)
        if k.get('gehne') or k.get('stree'): B.shape(lambda c: (c.new_sub_path(), c.arc(-16, -32, 11, 0, TAU)), T, .6); B.gol(-16, -32, 4.4, st['laal'])
        if not k.get('vanar'): B.shape(lambda c: (c.move_to(44, -116), c.curve_to(52, -110, 52, -98, 47, -94), c.curve_to(41, -98, 40, -110, 44, -116), c.close_path()), st['laal'] if st['tex'] != 'roshni' else '#e23a1c', 0)
        if k.get('stree'): B.gol(74, -46, 3.4, T)
        if k.get('munchh'): n = k['munchh']; B.shape(lambda c: (c.move_to(66, -40), c.curve_to(50, -44, 30, -34, 18-8*n, -44-6*n), c.curve_to(24, -22, 48, -24, 66, -33), c.close_path()), s.baal, .4)
        if k.get('daant'): [B.shape(lambda c, x=x: (c.move_to(x-4, -27), c.line_to(x, -12), c.line_to(x+4, -26), c.close_path()), '#fff6e0', .35) for x in (50, 61)]
        if k.get('daadhi'): D = k['daadhi'] if st['tex'] != 'roshni' else '#c9b8a0'; w = math.sin(t*1.2)*4; B.shape(lambda c: (c.move_to(-10, -44), c.curve_to(6, -30, 24, -36, 44, -40), c.curve_to(56, -44, 66, -40, 66, -34), c.curve_to(56, -34, 50, -28, 58, -22), c.curve_to(70, -16, 66, 30, 40+w, 84), c.curve_to(14, 60, -14, 10, -10, -44), c.close_path()), D, .8); [B.lakeer([(x, -20), (x+6, 16), (30+w+x*.2, 58)], L, 1.8, a=.45) for x in (4, 20, 36, 50)]
        getattr(s, 'sir_'+k['sir'])(B, t)
    def sir_mukut(s, B, t):
        st, c = s.st, B.c; T = st['sona']; B.shape(lambda c: (c.move_to(-50, -112), c.curve_to(-58, -170, -30, -218, -4, -262), c.curve_to(26, -218, 62, -170, 58, -112), c.close_path()), T, 1); [B.shape(lambda c, a=a, y=y: (c.move_to(-a, y), c.curve_to(-a*.4, y+9, a*.5, y+9, a+4, y)), None, .6) for a, y in ((52, -146), (44, -180), (28, -214))]; [B.gol(x, y, r, col) for x, y, r, col in ((3, -166, 11, st['laal']), (-28, -160, 6, st['neela']), (34, -160, 6, st['neela']), (1, -200, 7.5, st['patta']), (-2, -232, 5, st['laal']))]; B.gol(-4, -268, 9, T); B.shape(lambda c: (c.move_to(-56, -122), c.curve_to(-20, -112, 26, -112, 64, -122), c.line_to(62, -98), c.curve_to(24, -90, -22, -90, -54, -98), c.close_path()), T, .9); [B.gol(-42+i*16, -106+abs(i-3)*-1.2, 4.4, [st['laal'], st['malai']][i % 2]) for i in range(7)]
    def sir_mukut2(s, B, t): st = s.st; T = st['sona']; B.shape(lambda c: (c.move_to(-46, -110), c.curve_to(-44, -140, -30, -152, -20, -140), c.curve_to(-14, -170, -4, -186, 6, -200), c.curve_to(16, -186, 26, -170, 32, -140), c.curve_to(42, -152, 56, -140, 60, -110), c.curve_to(26, -98, -14, -98, -46, -110), c.close_path()), T, .95); [B.gol(x, y, r, c_) for x, y, r, c_ in ((6, -150, 9, st['laal']), (-26, -122, 5, st['neela']), (40, -122, 5, st['neela']), (6, -118, 5, st['patta']))]
    def sir_jata(s, B, t): st = s.st; h = '#6b4a34' if st['tex'] != 'roshni' else '#2a1a14'; B.shape(lambda c: (c.move_to(54, -92), c.curve_to(56, -132, 10, -146, -24, -134), c.curve_to(-70, -120, -72, -60, -56, -24), c.curve_to(-44, -10, -30, -20, -26, -48), c.curve_to(-24, -84, 10, -110, 54, -92), c.close_path()), h, .9); B.shape(lambda c: (c.move_to(-36, -132), c.curve_to(-50, -178, -24, -204, 6, -202), c.curve_to(38, -200, 48, -166, 32, -134), c.close_path()), h, .9); [B.lakeer([(-30+i*14, -138), (-26+i*12, -168), (-14+i*8, -194)], st['line'] or '#4a3020', 2, a=.5) for i in range(5)]; [B.gol(-34+i*11.4, -134+abs(i-3)*1.2, 5, '#7a3b16' if st['tex'] != 'roshni' else st['sona']) for i in range(7)]
    def sir_mor(s, B, t):
        s.sir_mukut2(B, t); st, c = s.st, B.c; c.save(); c.translate(6, -190); c.rotate(-.18+math.sin(t*1.6)*.05); B.lakeer([(0, 10), (0, -60)], '#2e7d4f', 5); B.shape(lambda c: (c.move_to(0, -26), c.curve_to(-40, -60, -30, -112, 0, -126), c.curve_to(30, -112, 40, -60, 0, -26), c.close_path()), '#2f9b63', .7); B.gol(0, -82, 19, '#e8b23a'); B.gol(0, -80, 12.5, '#1f6fb0'); B.gol(0, -78, 6.5, '#14235c'); c.restore()
    def sir_pagdi(s, B, t): st = s.st; B.shape(lambda c: (c.move_to(-58, -92), c.curve_to(-82, -150, -30, -186, 14, -180), c.curve_to(62, -176, 74, -130, 58, -96), c.curve_to(20, -84, -24, -84, -58, -92), c.close_path()), s.k2, 1); [B.shape(lambda c, i=i: (c.move_to(-60+i*4, -100-i*14), c.curve_to(-20, -118-i*16, 24, -108-i*20, 60-i*3, -132-i*10)), None, .55) for i in range(4)]; B.shape(lambda c: (c.move_to(48, -138), c.curve_to(56, -176, 50, -200, 34, -214), c.curve_to(30, -190, 32, -160, 40, -140), c.close_path()), st['malai'], .7); B.gol(46, -136, 10, st['sona'])
    def sir_seeng(s, B, t): st = s.st; [B.shape(lambda c, x=x, d=d: (c.move_to(x-15, -116), c.curve_to(x-20+d*20, -166, x+d*50, -176, x+d*56, -214), c.curve_to(x+d*72, -166, x+d*36, -124, x+15, -112), c.close_path()), '#e9dcc0', .85) for x, d in ((-26, -1), (32, 1))]; B.shape(lambda c: (c.move_to(-54, -122), c.curve_to(-20, -140, 26, -140, 60, -122), c.line_to(58, -98), c.curve_to(24, -92, -22, -92, -52, -98), c.close_path()), st['sona'], .9); [B.gol(-32+i*21, -112, 6, st['laal']) for i in range(4)]
    def sir_odhni(s, B, t): B.shape(lambda c: (c.move_to(50, -104), c.curve_to(36, -146, -40, -160, -70, -106), c.curve_to(-88, -60, -80, -10, -64, 34), c.curve_to(-40, 40, -30, 10, -34, -30), c.curve_to(-34, -80, 0, -112, 50, -104), c.close_path()), s.k2, .95, 1, ps=.7); B.lakeer([(49, -104), (4, -104), (-30, -70), (-34, -26), (-40, 26)], s.st['sona'], 5)
    def sir_shikha(s, B, t): B.shape(lambda c: (c.move_to(-40, -112), c.curve_to(-60, -150, -84, -130, -86+math.sin(t*2)*4, -84), c.curve_to(-70, -100, -52, -100, -40, -96), c.close_path()), s.baal, .7)
    def sir_baal(s, B, t): B.shape(lambda c: (c.move_to(56, -92), c.curve_to(60, -140, 0, -156, -34, -138), c.curve_to(-66, -120, -72, -70, -56, -36), c.curve_to(-40, -56, -30, -84, -8, -96), c.curve_to(10, -88, 34, -96, 56, -92), c.close_path()), s.baal, .8)
    def warli(s, B, t, H, baitha):
        """tikon wale log"""
        c, W_ = B.c, '#ffffff'; k = s.k; B.ink(W_); f = lambda p: (c.new_path(), c.move_to(*p[0]), [c.line_to(*q) for q in p[1:]], c.close_path(), c.fill()); f([(-66, -176), (66, -176), (0, -62)]); f([(0, -84), (58, 34), (-58, 34)]); B.gol(4, -224, 32, W_); B.lakeer([(2, -196), (0, -170)], W_, 9)
        if k.get('stree'): B.gol(-26, -246, 13, W_)
        if k['sir'] in ('mukut', 'mukut2', 'mor'): f([(-24, -252), (-30, -296), (-10, -274), (4, -308), (18, -274), (38, -296), (32, -252)])
        if k['sir'] == 'seeng': [B.lakeer([(4+d*20, -248), (4+d*40, -272), (4+d*36, -300)], W_, 8) for d in (-1, 1)]
        for j, (x, y, _) in enumerate(H): d = 1 if j == 0 else -1; e = kohni((d*62, -172), (x, y), d); B.lakeer([(d*62, -172), e, (x, y)], W_, 8); [B.lakeer([(x, y), (x+d*12*math.cos(a), y+16*math.sin(a))], W_, 4) for a in (-.6, 0, .6)]
        w = math.sin(t*4+s.i)*14
        if baitha: B.lakeer([(-40, 34), (-96, 70), (10, 84)], W_, 8); B.lakeer([(40, 34), (96, 70), (-10, 84)], W_, 8)
        else: [B.lakeer([(d*28, 34), (d*36+w*d*.6, 150), (d*30+w*d, 272), (d*30+w*d+24, 276)], W_, 8) for d in (-1, 1)]
        ch = s.haath
        if ch: s.cheez(B, ch, H[0][0], H[0][1])
# ------------------------------------------------------------------ sajawat ke hisse
def kamal(B, x, y, r, col=None):
    st, c = B.st, B.c; col = col or mel(st['laal'], '#ffffff', .45); c.save(); c.translate(x, y)
    for n, R, f in ((7, 1., 0.), (5, .8, .25)):
        for i in range(n): a = (i-(n-1)/2)*(2.3/n); c.save(); c.rotate(a); B.shape(lambda c: (c.move_to(0, r*.35), c.curve_to(-r*.42, -r*.1, -r*.26, -r*.7*R, 0, -r*1.05*R), c.curve_to(r*.26, -r*.7*R, r*.42, -r*.1, 0, r*.35), c.close_path()), mel(col, '#ffffff', f), .55); c.restore()
    c.restore()
def diya(B, x, y, z=1., t=0.):
    st, c = B.st, B.c; c.save(); c.translate(x, y); c.scale(z, z); f = 1+.08*math.sin(t*13+x)+.05*math.sin(t*23+x); B.shape(lambda c: (c.move_to(-32, -4), c.curve_to(-26, 22, 26, 22, 32, -4), c.curve_to(14, 4, -14, 4, -32, -4), c.close_path()), '#b9622a' if st['tex'] != 'mitti' else '#ffffff', .7); c.translate(0, -2); c.scale(1, f); B.shape(lambda c: (c.move_to(0, 0), c.curve_to(-13, -10, -9, -28, 0, -46), c.curve_to(9, -28, 13, -10, 0, 0), c.close_path()), '#ffb22a' if st['tex'] != 'mitti' else '#ffffff', 0); B.shape(lambda c: (c.move_to(0, -2), c.curve_to(-6, -8, -4, -18, 0, -27), c.curve_to(4, -18, 6, -8, 0, -2), c.close_path()), '#fff3b8', 0); c.restore()
