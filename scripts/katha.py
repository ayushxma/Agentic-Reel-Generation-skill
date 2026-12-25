from cfg import caption_y, watermark
from series import series_label
"""katha.py: mythology ki animated reel, 12 art styles mein.

  python3 katha.py reel.json --sheet               har scene ki ek tasveer, ek saath
  python3 katha.py reel.json --dekho 1,4.5,8       sirf in second ki badi tasveerein
  python3 katha.py reel.json reel.mp4 --chhota     aadhe size mein, jaldi dekhne ke liye
  python3 katha.py reel.json reel.mp4              poori reel, 1080x1920

reel.json kaise likhein: references mein scenes.md"""
import sys, os, json, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from chitra import *
import caption as cap
from jodo import chalao
W, H, PAD = 1080, 1920, 90; GY = 1300     # GY: zameen ki rekha
# ------------------------------------------------------------------ jagah ke hisse
def rasta(p, close=True):
    def f(c): c.move_to(*p[0]); [c.line_to(*q) for q in p[1:]]; c.close_path() if close else None
    return f
def dibba(x, y, w, h): return lambda c: c.rectangle(x, y, w, h)
def mandal(B, x, y, R, t=0.):
    """bada suraj ya chaand, style ke hisaab se sajaaya hua"""
    st, c = B.st, B.c; k = st['tex']; T = st['sona']
    if k == 'mitti':
        c.new_path(); [c.line_to(x+R*.62*(i/60)*math.cos(i*.42), y+R*.62*(i/60)*math.sin(i*.42)) for i in range(60)]; B.ink('#ffffff'); c.set_line_width(6); c.stroke(); B.lakeer([(x+R*.7*math.cos(a*TAU/40), y+R*.7*math.sin(a*TAU/40)) for a in range(41)], '#ffffff', 6); [B.lakeer([(x+R*.78*math.cos(a), y+R*.78*math.sin(a)), (x+R*math.cos(a), y+R*math.sin(a))], '#ffffff', 5) for a in [i*TAU/28 for i in range(28)]]; return
    if k == 'watercolor': [B.gol(x, y, R*q, ['#fbe3b4', '#f9d08f', '#f7bd7c'][i], .55) for i, q in enumerate((1., .8, .62))]; return
    if k == 'roshni':
        for i in range(36): a = i*TAU/36; g = ca.LinearGradient(x, y, x+R*2.6*math.cos(a), y+R*2.6*math.sin(a)); g.add_color_stop_rgba(0, *rgb('#ffcf7a'), .30); g.add_color_stop_rgba(1, *rgb('#ffcf7a'), 0); c.new_path(); c.move_to(x, y); c.line_to(x+R*2.6*math.cos(a-.035), y+R*2.6*math.sin(a-.035)); c.line_to(x+R*2.6*math.cos(a+.035), y+R*2.6*math.sin(a+.035)); c.close_path(); c.set_source(g); c.fill()
        g = ca.RadialGradient(x, y, 0, x, y, R*1.5); g.add_color_stop_rgba(0, *rgb('#ffe7b0'), .75); g.add_color_stop_rgba(.4, *rgb('#e2a040'), .32); g.add_color_stop_rgba(1, *rgb('#e2a040'), 0); c.set_source(g); c.rectangle(x-R*2, y-R*2, R*4, R*4); c.fill(); [B.lakeer([(x+R*q*math.cos(a*TAU/60), y+R*q*math.sin(a*TAU/60)) for a in range(61)], T, 2.4, a=.8) for q in (.72, .8)]; [B.gol(x+R*.76*math.cos(i*TAU/30), y+R*.76*math.sin(i*TAU/30), 4, T) for i in range(30)]; return
    if k == 'kaagaz' and st['border'] == 'pahari': B.gol(x, y, R*.62, '#fff6dc'); B.gol(x, y, R*.8, '#fff6dc', .22); return
    n = 28 if k != 'halftone' else 20
    for i in range(n): c.save(); c.translate(x, y); c.rotate(i*TAU/n); B.shape(lambda c: (c.move_to(-R*.088, -R*.76), c.curve_to(-R*.1, -R*.9, -R*.03, -R*.98, 0, -R*1.08), c.curve_to(R*.03, -R*.98, R*.1, -R*.9, R*.088, -R*.76), c.close_path()), [T, st['malai']][i % 2], .7); c.restore()
    B.shape(lambda c: (c.new_sub_path(), c.arc(x, y, R*.78, 0, TAU)), st['laal'] if k != 'chhaya' else '#e2571c', .9); [B.gol(x+R*.69*math.cos(i*TAU/36), y+R*.69*math.sin(i*TAU/36), R*.026, st['malai']) for i in range(36)]
    B.shape(lambda c: (c.new_sub_path(), c.arc(x, y, R*.6, 0, TAU)), T, .9)
    for i in range(16): c.save(); c.translate(x, y); c.rotate(i*TAU/16); B.shape(lambda c: (c.move_to(0, -R*.2), c.curve_to(-R*.1, -R*.32, -R*.08, -R*.46, 0, -R*.55), c.curve_to(R*.08, -R*.46, R*.1, -R*.32, 0, -R*.2), c.close_path()), [st['laal'], st['neela']][i % 2], .55); c.restore()
    B.shape(lambda c: (c.new_sub_path(), c.arc(x, y, R*.19, 0, TAU)), st['malai'], .7); B.gol(x, y, R*.09, st['laal'])
def badal(B, x, y, s=1., col=None):
    st = B.st; col = col or (st['malai'] if st['tex'] not in ('roshni',) else '#222750'); c = B.c
    if st['tex'] == 'mitti': return
    c.save(); c.translate(x, y); c.scale(s, s); P = [lambda c, a=a: (c.new_sub_path(), c.arc(a[0], a[1], a[2], 0, TAU)) for a in ((-92, 4, 34), (-46, -22, 46), (14, -34, 54), (70, -10, 42), (112, 10, 26))]+[lambda c: c.rectangle(-108, 6, 224, 30)]; B.milap(P, col, .7)
    if st['line']: [B.lakeer([(cx+r*.55*math.cos(a), cy+r*.55*math.sin(a)) for a in [2.6+i*.32 for i in range(11)]], st['line'], 3, a=.75) for cx, cy, r in ((-46, -22, 46), (14, -34, 54), (70, -10, 42))]
    c.restore()
def ped(B, x, b, h, seed=0, col=None):
    st, c = B.st, B.c; r = random.Random(seed); g = col or st['patta']; k = st['tex']; T = st['tana']
    if k == 'mitti':
        B.lakeer([(x, b), (x, b-h)], '#ffffff', 7)
        for i in range(9): y = b-h*(.34+.074*i); L = h*.30*(1-i*.075); [(B.lakeer([(x, y), (x+d*L, y-L*.62)], '#ffffff', 4.5), [B.lakeer([(x+d*L*q, y-L*.62*q), (x+d*(L*q+15), y-L*.62*q+3)], '#ffffff', 3.4) for q in (.35, .55, .75, 1.)]) for d in (-1, 1)]
        return
    if st['pat'] == 'gond':
        def sh(x, y, a, L, w, d):
            x2, y2 = x+L*math.cos(a), y+L*math.sin(a); B.lakeer([(x, y), (x2, y2)], T, w)
            if d == 0: [B.shape(lambda c, q=q: (c.save(), c.translate(x2+13*math.cos(q), y2+13*math.sin(q)), c.rotate(q), c.scale(15, 7), c.new_sub_path(), c.arc(0, 0, 1, 0, TAU), c.restore()), [g, st['sona'], '#4fb36c'][int(abs(q)*3) % 3], .6) for q in (a-.9, a, a+.9)]; return
            [sh(x2, y2, a+z+r.uniform(-.1, .1), L*.74, w*.68, d-1) for z in (-.48, .42)]
        sh(x, b, -math.pi/2, h*.3, h*.055, 4); return
    w = h*.052; B.shape(lambda c: (c.move_to(x-w*1.5, b+4), c.curve_to(x-w*.6, b-h*.2, x-w*1.1, b-h*.36, x-w*.7, b-h*.52), c.line_to(x+w*.7, b-h*.52), c.curve_to(x+w*1.1, b-h*.36, x+w*.6, b-h*.2, x+w*1.5, b+4), c.close_path()), T, .9); cy = b-h*.68; rx, ry = h*.27, h*.32
    if k == 'watercolor': [B.gol(x+r.uniform(-1, 1)*rx*.6, cy+r.uniform(-1, 1)*ry*.6, rx*r.uniform(.42, .7), mel(g, ['#ffffff', '#7fc09a', '#f4d58a'][i % 3], .3), .5) for i in range(14)]; return
    B.shape(lambda c: (c.save(), c.translate(x, cy), c.scale(rx, ry), c.new_sub_path(), c.arc(0, 0, 1, 0, TAU), c.restore()), mel(g, '#000000', .28), 1); c.save(); c.new_path(); c.save(); c.translate(x, cy); c.scale(rx, ry); c.arc(0, 0, 1, 0, TAU); c.restore(); c.clip(); q = h*.062; j = 0; y = cy-ry-q
    while y < cy+ry+q:
        i = 0; xx = x-rx-q+(j % 2)*q*.8
        while xx < x+rx+q: c.save(); c.translate(xx, y); c.rotate((xx-x)/rx*.7); B.shape(lambda c: (c.move_to(0, -q*.95), c.curve_to(q*.62, -q*.4, q*.5, q*.4, 0, q*.8), c.curve_to(-q*.5, q*.4, -q*.62, -q*.4, 0, -q*.95), c.close_path()), [g, mel(g, st['sona'], .28), mel(g, '#ffffff', .18)][(i*2+j) % 3], .38); c.restore(); xx += q*1.25; i += 1
        y += q*1.12; j += 1
    c.restore(); B.rekha(_gola(B, x, cy, rx, ry), 1)
    if st['tex'] not in ('roshni',): [B.gol(x+rx*.75*math.cos(a)*r.uniform(.2, 1), cy+ry*.75*math.sin(a)*r.uniform(.2, 1), h*.016, [st['laal'], st['sona'], st['malai']][i % 3]) for i, a in enumerate([i*TAU/9 for i in range(9)])]
def _gola(B, x, y, rx, ry): c = B.c; c.new_path(); c.save(); c.translate(x, y); c.scale(rx, ry); c.arc(0, 0, 1, 0, TAU); c.restore(); return c.copy_path()
def pahad(B, base, amp, seed, col, snow=True, pat=1, n=5):
    st = B.st; r = random.Random(seed); w = (W+2*PAD)/n; xs = [-PAD-w*.5+i*w*.5 for i in range(2*n+4)]; pk = []
    P = [(-PAD-60, H+PAD)]
    for i, x in enumerate(xs): y = base-(amp*r.uniform(.62, 1.) if i % 2 else amp*r.uniform(.02, .2)); P.append((x+r.uniform(-24, 24), y)); pk.append(P[-1]) if i % 2 else None
    P.append((W+PAD+60, H+PAD)); f = rasta(P)
    if st['tex'] == 'mitti': B.lakeer(P[1:-1], '#ffffff', 6); [B.lakeer([(x, y+18+i*22), (x-(i+1)*13, y+42+i*26)], '#ffffff', 3) for x, y in pk for i in range(5)]; return
    B.shape(f, col, 1, pat)
    if snow and st['tex'] != 'roshni': [B.shape(rasta([(x, y+2), (x+amp*.13, y+amp*.24), (x+amp*.05, y+amp*.19), (x-amp*.01, y+amp*.27), (x-amp*.07, y+amp*.18), (x-amp*.14, y+amp*.25)]), '#ffffff' if st['tex'] != 'chhaya' else '#ffe9b8', .6) for x, y in pk]
def zameen(B, y=GY, col=None):
    st, c = B.st, B.c; col = col or st['zameen']; T = st['sona']
    if st['tex'] == 'mitti': B.shape(dibba(-PAD-9, y, W+2*PAD+18, H), col, .8); [B.shape(rasta([(-PAD+i*46, y+8), (-PAD+i*46+23, y+44), (-PAD+i*46+46, y+8)]), '#ffffff', 0) for i in range(int((W+2*PAD)/46)+1)]; [B.gol(-PAD+i*46, y+62, 5, '#ffffff') for i in range(int((W+2*PAD)/46)+1)]; return
    if st['tex'] == 'watercolor': B.shape(lambda c: (c.move_to(-PAD, y+20), c.curve_to(200, y-26, 700, y+44, W+PAD, y-6), c.line_to(W+PAD, H+PAD), c.line_to(-PAD, H+PAD), c.close_path()), col, 0); [B.gol(random.Random(i).uniform(0, W), y+60+random.Random(i+9).uniform(0, 500), 60, mel(col, '#ffffff', .4), .35) for i in range(16)]; return
    if st['tex'] == 'roshni':
        g = ca.LinearGradient(0, y, 0, y+420); g.add_color_stop_rgba(0, *rgb('#5a3a1c'), 1); g.add_color_stop_rgba(.25, *rgb('#24160f'), 1); g.add_color_stop_rgba(1, *rgb('#0b0a12'), 1); c.set_source(g); c.rectangle(-PAD, y, W+2*PAD, H+PAD-y); c.fill(); B.lakeer([(-PAD, y), (W+PAD, y)], T, 2.4, a=.7); return
    B.shape(dibba(-PAD-9, y+42, W+2*PAD+18, H+PAD-y), col, 1, 1, pc=mel(col, st['malai'], .42), ps=1.5); B.shape(dibba(-PAD-9, y, W+2*PAD+18, 42), T, .9); n = int((W+2*PAD)/54)+1; [B.shape(lambda c, i=i: (c.move_to(-PAD+i*54, y+42), c.curve_to(-PAD+i*54, y+12, -PAD+i*54+54, y+12, -PAD+i*54+54, y+42), c.close_path()), [st['laal'], st['patta']][i % 2], .5) for i in range(n)]; [B.gol(-PAD+i*54+27, y+33, 5, st['malai']) for i in range(n)]
def lehar(B, y0, y1, col=None, boat=False):
    st = B.st; col = col or st['paani']; c = B.c
    if st['tex'] == 'mitti':
        for j in range(5): B.lakeer([(-PAD+i*20, y0+j*34+9*math.sin(i*.9+j)) for i in range(int((W+2*PAD)/20)+2)], '#ffffff', 4)
        return
    B.shape(dibba(-PAD-9, y0, W+2*PAD+18, y1-y0), col, .9); j = 0; y = y0+26; lt = mel(col, '#ffffff', .55)
    while y < y1+20: [B.lakeer([(x+30*math.cos(a), y+22-26*math.sin(a)) for a in [math.pi*i/8 for i in range(9)]], lt, 3.4, a=.85) or B.lakeer([(x+16*math.cos(a), y+22-14*math.sin(a)) for a in [math.pi*i/6 for i in range(7)]], lt, 2.4, a=.6) for x in range(-PAD+(j % 2)*30, W+PAD+30, 60)]; y += 34; j += 1
def shikhar(B, x, b, w, h, col=None, jyoti=True):
    st, c = B.st, B.c; col = col or st['patthar']; T = st['sona'] if col != st['sona'] else st['laal']; L = st['line']
    if st['tex'] == 'mitti':
        B.shape(dibba(x-w/2, b-h*.36, w, h*.36), None, 1, line='#ffffff'); B.shape(rasta([(x-w*.6, b-h*.36), (x+w*.6, b-h*.36), (x, b-h*.92)]), None, 1, line='#ffffff'); c.save(); c.new_path(); rasta([(x-w*.6, b-h*.36), (x+w*.6, b-h*.36), (x, b-h*.92)])(c); c.clip(); B.design('jaali', '#ffffff', None, 1.3); c.restore(); B.shape(dibba(x-w*.16, b-h*.22, w*.32, h*.22), '#ffffff', 0); B.lakeer([(x, b-h*.92), (x, b-h*1.06)], '#ffffff', 5); B.shape(rasta([(x, b-h*1.06), (x+w*.24, b-h*1.02), (x, b-h*.98)]), '#ffffff', 0); return
    dark = st['tex'] == 'roshni'
    P = lambda c: (c.move_to(x-w*.44, b-h*.34), c.curve_to(x-w*.44, b-h*.58, x-w*.30, b-h*.78, x-w*.12, b-h*.87), c.line_to(x+w*.12, b-h*.87), c.curve_to(x+w*.30, b-h*.78, x+w*.44, b-h*.58, x+w*.44, b-h*.34), c.close_path()); B.shape(P, col, 1); c.save(); c.new_path(); P(c); c.clip()
    for i in range(9): B.shape(dibba(x-w*.5, b-h*(.36+i*.06), w, h*.018), T if not dark else col, .35); [B.gol(x-w*.42+j*w*.12, b-h*(.385+i*.06), w*.017, st['laal'] if not dark else st['sona']) for j in range(8)]
    B.shape(lambda c: (c.move_to(x-w*.16, b-h*.34), c.curve_to(x-w*.16, b-h*.6, x-w*.1, b-h*.78, x-w*.04, b-h*.87), c.line_to(x+w*.04, b-h*.87), c.curve_to(x+w*.1, b-h*.78, x+w*.16, b-h*.6, x+w*.16, b-h*.34), c.close_path()), mel(col, st['malai'] if not dark else '#000000', .3), .6); c.restore()
    B.shape(lambda c: (c.save(), c.translate(x, b-h*.885), c.scale(w*.17, h*.022), c.new_sub_path(), c.arc(0, 0, 1, 0, TAU), c.restore()), T, .7); B.shape(lambda c: (c.move_to(x-w*.05, b-h*.905), c.curve_to(x-w*.1, b-h*.94, x-w*.03, b-h*.95, x, b-h*.985), c.curve_to(x+w*.03, b-h*.95, x+w*.1, b-h*.94, x+w*.05, b-h*.905), c.close_path()), st['sona'], .7); B.lakeer([(x, b-h*.98), (x, b-h*1.1)], L or '#8a6a4a', 5); B.shape(rasta([(x, b-h*1.1), (x+w*.3, b-h*1.065), (x, b-h*1.03)]), st['laal'], .7)
    B.shape(dibba(x-w*.5, b-h*.34, w, h*.34), mel(col, st['laal'], .16), 1); [B.shape(dibba(x+sx*w*.40-w*.045, b-h*.31, w*.09, h*.31), st['malai'] if not dark else col, .7) for sx in (-1, 1)]; B.shape(dibba(x-w*.56, b-h*.36, w*1.12, h*.035), T, .8); B.shape(dibba(x-w*.58, b-h*.03, w*1.16, h*.03), T, .7)
    D = lambda c, q=1.: (c.move_to(x-w*.2*q, b-h*.03), c.line_to(x-w*.2*q, b-h*.17), c.curve_to(x-w*.2*q, b-h*.25, x-w*.06, b-h*.262, x, b-h*(.262+.03*q)), c.curve_to(x+w*.06, b-h*.262, x+w*.2*q, b-h*.25, x+w*.2*q, b-h*.17), c.line_to(x+w*.2*q, b-h*.03), c.close_path()); B.shape(lambda c: D(c, 1.18), st['laal'], .7); B.shape(D, '#ffcf6a' if jyoti else '#2a120a', .6); B.gol(x, b-h*.1, w*.09, '#fff3b8') if jyoti else None; diya(B, x, b-h*.045, w/330, 0) if jyoti else None
def jhopdi(B, x, b, w):
    st = B.st; ms = st['tex'] == 'mitti'; B.shape(dibba(x-w*.38, b-w*.44, w*.76, w*.44), mel(st['zameen'], st['malai'], .5) if not ms else None, 1); B.shape(dibba(x-w*.1, b-w*.32, w*.2, w*.32), '#3a1d0e' if not ms else '#ffffff', .6); B.shape(lambda c: (c.move_to(x-w*.56, b-w*.38), c.curve_to(x-w*.3, b-w*.7, x-w*.1, b-w*.84, x, b-w*.9), c.curve_to(x+w*.1, b-w*.84, x+w*.3, b-w*.7, x+w*.56, b-w*.38), c.close_path()), st['sona'] if not ms else None, 1); [B.lakeer([(x+i*w*.02, b-w*.86), (x+i*w*.1, b-w*.4)], st['line'] or '#b9925a', 2.6, a=.55) for i in range(-5, 6)]
def mehraab(B, x0, x1, y0, b, col, col2):
    """mahal ki mehraab: andar khaali"""
    st = B.st; m = (x0+x1)/2; w = x1-x0; C = lambda c: (c.move_to(x0, b), c.line_to(x0, y0+w*.46), *[c.curve_to(x0+w*.5*(i/4)+2, y0+w*(.46-.105*i)-w*.10, x0+w*.5*((i+1)/4)-w*.05, y0+w*(.46-.105*(i+1))-w*.06, x0+w*.5*((i+1)/4), y0+w*(.46-.105*(i+1))) for i in range(4)], *[c.curve_to(m+w*.5*(i/4)+w*.05, y0+w*(.04+.105*i)-w*.06, m+w*.5*((i+1)/4)-2, y0+w*(.04+.105*(i+1))-w*.10, m+w*.5*((i+1)/4), y0+w*(.04+.105*(i+1))) for i in range(4)], c.line_to(x1, b)); return C
def mahal(B):
    st, c = B.st, B.c; dark = st['tex'] == 'roshni'; ms = st['tex'] == 'mitti'; col = st['patthar'] if not dark else '#191b38'; c.save()
    A = mehraab(B, 190, 890, 330, GY, None, None); c.new_path(); c.rectangle(-PAD-9, -PAD, W+2*PAD+18, GY+PAD); A(c); c.close_path(); c.set_fill_rule(ca.FILL_RULE_EVEN_ODD); P = c.copy_path(); B.ink(col if not ms else st['beech']); c.fill_preserve(); c.clip(); B.design(st['pat'] if st['pat'] != 'none' else 'bindi', mel(col, st['malai'], .5) if not ms else '#ffffff', P, 1.5) if st['tex'] != 'watercolor' else None; c.restore(); c.set_fill_rule(ca.FILL_RULE_WINDING); B.rekha(P, 1.1)
    c.new_path(); A(c); B.ink(st['sona'] if not ms else '#ffffff'); c.set_line_width(20 if not dark else 5); c.stroke(); c.new_path(); A(c); B.ink(st['laal'] if not ms else '#ffffff', 1 if not dark else 0); c.set_line_width(7); c.stroke()
    for sx in (-1, 1):
        x = W/2+sx*430; B.shape(dibba(x-46, 640, 92, GY-640), mel(col, st['malai'], .35) if not ms else None, 1); [B.shape(dibba(x-60-q*6, y, 120+q*12, 30), st['sona'] if not ms else '#ffffff', .8) for y, q in ((612, 1), (650, 0), (GY-34, 1), (GY-70, 0))]; [B.shape(lambda c, i=i: (c.move_to(x, 720+i*104), c.line_to(x+26, 754+i*104), c.line_to(x, 788+i*104), c.line_to(x-26, 754+i*104), c.close_path()), [st['laal'], st['neela']][i % 2] if not ms else '#ffffff', .6) for i in range(5)] if not dark else None
        if not ms: B.shape(lambda c: (c.move_to(W/2+sx*352, 470), c.curve_to(W/2+sx*230, 520, W/2+sx*262, 760, W/2+sx*346, 880), c.curve_to(W/2+sx*318, 1000, W/2+sx*330, 1140, W/2+sx*300, GY), c.line_to(W/2+sx*366, GY), c.line_to(W/2+sx*366, 470), c.close_path()), st['laal'], .9, 1, ps=1.1); B.shape(lambda c: c.rectangle(W/2+sx*346-24, 868, 48, 24), st['sona'], .7)
class Jagah:
    """parat: (tasveer, gehraai). gehraai 0 = bahut door, 1 = saamne"""
    def __init__(s, naam, st, z, seed=1, suraj=None):
        s.st, s.z, s.L = st, z, []; k = st['tex']; r = random.Random(seed); s.naam = naam
        B = s.kalam(); c = B.c; g = ca.LinearGradient(0, -PAD, 0, GY); g.add_color_stop_rgb(0, *rgb(st['aas'][0])); g.add_color_stop_rgb(1, *rgb(st['aas'][1])); c.set_source(g); c.paint()
        if k in ('kapda', 'kaagaz') and st['border'] in ('kamal', 'machhli'): c.save(); c.rectangle(-PAD, -PAD, W+2*PAD, H+2*PAD); c.clip(); B.design('booti', mel(st['aas'][0], st['malai'], .45) if st['border'] == 'kamal' else mel(st['aas'][0], st['laal'], .34), None, 1.9); c.restore()
        if k == 'halftone': [(B.ink('#f7ecd2', .8), c.new_path(), c.move_to(540, 620), c.line_to(540+2400*math.cos(a), 620+2400*math.sin(a)), c.line_to(540+2400*math.cos(a+.1), 620+2400*math.sin(a+.1)), c.fill()) for a in [i*TAU/16 for i in range(16)]]
        if k == 'watercolor': [B.gol(r.uniform(0, W), r.uniform(0, GY), r.uniform(120, 320), ['#c9e4f6', '#f9d9e2', '#fdeccb', '#d9d0f0'][i % 4], .35) for i in range(16)]
        if k in ('roshni',) or (st['border'] == 'pahari'): [B.gol(r.uniform(-PAD, W+PAD), r.uniform(-PAD, 900), r.uniform(1.6, 4.4), '#fff3cf', r.uniform(.4, .95)) for _ in range(120)]
        if k == 'chhaya': g = ca.RadialGradient(540, 1240, 60, 540, 900, 1150); g.add_color_stop_rgba(0, 1, .97, .78, 1); g.add_color_stop_rgba(.5, 1, .84, .52, .5); g.add_color_stop_rgba(1, .62, .3, .08, .55); c.set_source(g); c.paint()
        big = {'mandir': (540, 560, 330), 'van': (760, 430, 200), 'nadi': (540, 640, 300), 'pahad': (740, 400, 210), 'mahal': (540, 640, 250), 'aakash': (540, 640, 360), 'ashram': (300, 430, 200), 'yuddh': (540, 520, 300)}
        if naam not in big: raise SystemExit(f'"{naam}" naam ki jagah nahi hai. Ye hain: '+', '.join(big))
        if suraj is not False: mandal(B, *big[naam])
        s.add(B, .06); getattr(s, naam)(r)
    def kalam(s): B = Kalam(W+2*PAD, H+2*PAD, s.st, s.z); B.c.translate(PAD, PAD); return B
    def add(s, B, d): s.L.append((B.arr(), d))
    def layer(s, d, *f): B = s.kalam(); [g(B) for g in f]; s.add(B, d)
    def mandir(s, r): st = s.st; s.layer(.16, lambda B: [badal(B, x, y, q) for x, y, q in ((150, 300, 1.05), (930, 380, .9), (880, 160, .7))]); s.layer(.34, lambda B: [ped(B, x, GY+10, h, i) for i, (x, h) in enumerate(((-10, 520), (1090, 560)))], lambda B: [shikhar(B, x, GY+6, 260, 560, mel(st['patthar'], st['laal'], .3) if st['tex'] not in ('mitti', 'roshni') else None) for x in (250, 830)]); s.layer(.5, lambda B: shikhar(B, 540, GY+10, 440, 960)); s.layer(.72, zameen)
    def van(s, r): st = s.st; g = st['patta']; f = (lambda q: mel(g, st['aas'][1], q)) if st['tex'] != 'mitti' else (lambda q: None); s.layer(.16, lambda B: [badal(B, x, y, q) for x, y, q in ((230, 260, 1.), (900, 190, .7))]); s.layer(.28, lambda B: [ped(B, x, GY-60, h, i, f(.5)) for i, (x, h) in enumerate(((90, 560), (330, 620), (600, 580), (850, 640), (1080, 560)))] if st['tex'] != 'mitti' else None); s.layer(.5, lambda B: zameen(B, GY-70, mel(st['beech'], '#000000', .12) if st['tex'] != 'mitti' else None) if st['tex'] not in ('mitti', 'roshni') else None, lambda B: [ped(B, x, GY+12, h, i+7) for i, (x, h) in enumerate(((40, 900), (1040, 960)))]); s.layer(.72, zameen)
    def nadi(s, r): st = s.st; s.layer(.14, lambda B: [badal(B, x, y, q) for x, y, q in ((170, 330, 1.), (930, 260, .85))]); s.layer(.26, lambda B: pahad(B, 1010, 190, 4, st['door'], False, None)); s.layer(.38, lambda B: [shikhar(B, x, 1050, w, h, None if st['tex'] in ('mitti', 'roshni') else mel(st['patthar'], st['laal'], .25)) for x, w, h in ((180, 150, 330), (900, 170, 370))], lambda B: [ped(B, x, 1054, h, i) for i, (x, h) in enumerate(((330, 260), (420, 220), (760, 240), (1050, 270), (20, 250)))]); s.layer(.56, lambda B: lehar(B, 1046, GY+20), lambda B: [kamal(B, x, y, q) for x, y, q in ((130, 1160, 34), (420, 1120, 24), (690, 1210, 36), (960, 1130, 28))]); s.layer(.74, zameen)
    def pahad(s, r): st = s.st; s.layer(.12, lambda B: [badal(B, x, y, q) for x, y, q in ((220, 420, 1.1), (930, 640, .8), (520, 230, .6))]); s.layer(.22, lambda B: pahad(B, 980, 420, 3, st['door'], True, None, 4)); s.layer(.36, lambda B: pahad(B, 1140, 330, 8, mel(st['door'], st['beech'], .55), True, 1, 5)); s.layer(.52, lambda B: pahad(B, 1270, 180, 15, st['beech'], False, 1, 6), lambda B: [ped(B, x, GY+10, h, i) for i, (x, h) in enumerate(((60, 420), (190, 330), (910, 360), (1040, 460)))]); s.layer(.74, zameen)
    def mahal(s, r): st = s.st; s.layer(.2, lambda B: [badal(B, x, y, .8) for x, y in ((330, 560), (760, 520))], lambda B: pahad(B, 1200, 200, 5, st['beech'], False, 1, 5)); s.layer(.46, mahal); s.layer(.7, zameen)
    def aakash(s, r): st = s.st; s.layer(.2, lambda B: [badal(B, x, y, q) for x, y, q in ((120, 360, 1.2), (960, 300, 1.), (540, 170, .8))]); s.layer(.44, lambda B: [badal(B, x, y, q) for x, y, q in ((40, 1130, 1.9), (420, 1190, 1.7), (800, 1150, 2.), (1080, 1200, 1.8))]); s.layer(.7, lambda B: [badal(B, x, y, q) for x, y, q in ((-20, 1420, 2.6), (380, 1450, 2.5), (780, 1430, 2.7), (1110, 1460, 2.5), (180, 1620, 3.), (620, 1640, 3.1), (1020, 1630, 3.), (400, 1850, 3.4), (860, 1860, 3.4), (0, 1870, 3.2))])
    def ashram(s, r): st = s.st; s.layer(.14, lambda B: [badal(B, x, y, q) for x, y, q in ((820, 300, 1.),)]); s.layer(.24, lambda B: pahad(B, 1080, 230, 6, st['door'], False, None, 4)); s.layer(.44, lambda B: [ped(B, x, GY-20, h, i, mel(st['patta'], st['aas'][1], .3) if st['tex'] != 'mitti' else None) for i, (x, h) in enumerate(((440, 460), (640, 400)))], lambda B: jhopdi(B, 850, GY+8, 460), lambda B: ped(B, 90, GY+10, 940, 3)); s.layer(.74, zameen)
    def yuddh(s, r):
        st = s.st; col = mel(st['door'], '#000000', .2) if st['tex'] != 'mitti' else '#ffffff'
        def bhaale(B, y, h, n, sd):
            q = random.Random(sd)
            for i in range(n): x = -PAD+(W+2*PAD)*(i+q.random()*.7)/n; k = h*q.uniform(.8, 1.15); B.lakeer([(x, y), (x+q.uniform(-14, 14), y-k)], st['line'] or '#8a6a6a', 5); xx = x; B.shape(rasta([(xx-8, y-k), (xx, y-k-34), (xx+8, y-k)]), st['sona'], .5); (B.shape(lambda c: (c.move_to(xx, y-k+4), c.line_to(xx+92, y-k+26), c.line_to(xx+60, y-k+42), c.line_to(xx+92, y-k+62), c.line_to(xx, y-k+74), c.close_path()), [st['laal'], st['neela'], st['sona']][i % 3], .7) if i % 3 == 0 else None)
        s.layer(.16, lambda B: [badal(B, x, y, q) for x, y, q in ((160, 280, 1.), (900, 330, 1.1))]); s.layer(.32, lambda B: bhaale(B, GY-20, 420, 17, 2)); s.layer(.5, lambda B: bhaale(B, GY+20, 330, 13, 5)); s.layer(.74, zameen)
# ------------------------------------------------------------------ border
def kinara(st, z):
    B = Kalam(W, H, st, z); c = B.c; k = st['border']; T, R, N, M, G = st['sona'], st['laal'], st['neela'], st['malai'], st['patta']
    def patti(d, w, col): c.new_path(); c.set_fill_rule(ca.FILL_RULE_EVEN_ODD); c.rectangle(d, d, W-2*d, H-2*d); c.rectangle(d+w, d+w, W-2*d-2*w, H-2*d-2*w); B.ink(col); c.fill(); c.set_fill_rule(ca.FILL_RULE_WINDING)
    def rek(d, w=4, col=None): c.new_path(); c.rectangle(d, d, W-2*d, H-2*d); B.ink(col or st['line'] or T); c.set_line_width(w); c.stroke()
    def ghoom(d, step, f):
        """kinare ke chaaron taraf f(i) banao, bahar ki taraf munh"""
        nx, ny = round((W-2*d)/step), round((H-2*d)/step); sx, sy = (W-2*d)/nx, (H-2*d)/ny
        for i in range(nx):
            for y, a in ((d, 0), (H-d, math.pi)): c.save(); c.translate(d+(i+.5)*sx, y); c.rotate(a); f(i); c.restore()
        for i in range(ny):
            for x, a in ((d, -math.pi/2), (W-d, math.pi/2)): c.save(); c.translate(x, d+(i+.5)*sy); c.rotate(a); f(i); c.restore()
    if k == 'kamal':
        patti(0, 20, st['line']); patti(6, 58, R); rek(6, 4); rek(64, 4); ghoom(36, 58, lambda i: (B.shape(lambda c: (c.move_to(0, 14), c.curve_to(-20, 4, -14, -14, 0, -20), c.curve_to(14, -14, 20, 4, 0, 14), c.close_path()), M, .5), [B.shape(lambda c, q=q: (c.move_to(q*5, 13), c.curve_to(q*24, 10, q*28, -6, q*22, -14), c.curve_to(q*10, -10, q*4, 0, q*5, 13), c.close_path()), G, .4) for q in (-1, 1)], B.gol(0, -3, 4.4, R))); patti(66, 14, T); rek(80, 4); ghoom(73, 25, lambda i: B.gol(0, 0, 3.6, R))
    elif k == 'machhli':
        patti(0, 78, M); rek(5, 5); rek(76, 5); ghoom(18, 34, lambda i: B.shape(rasta([(-15, 9), (0, -10), (15, 9)]), [R, G, T][i % 3], .45)); rek(32, 3); ghoom(54, 92, lambda i: (B.shape(lambda c: (c.move_to(-34, 0), c.curve_to(-18, -20, 12, -18, 24, 0), c.curve_to(12, 18, -18, 20, -34, 0), c.close_path()), [R, N][i % 2], .5), B.shape(rasta([(22, 0), (40, -14), (35, 0), (40, 14)]), T, .5), B.gol(-20, -3, 4, M), B.gol(-20, -3, 1.8, '#17100a'), [B.lakeer([(x, -10), (x+4, 0), (x, 10)], M, 2.2) for x in (-6, 2, 10)]))
    elif k == 'tikon': patti(0, 62, st['zameen']); rek(8, 5, M); rek(60, 5, M); ghoom(34, 44, lambda i: B.shape(rasta([(-19, 15), (0, -15), (19, 15)]), M if i % 2 else None, .8, line=M)); ghoom(72, 24, lambda i: B.gol(0, 0, 3.6, M))
    elif k == 'saada': rek(22, 9, R); rek(38, 3.4)
    elif k == 'gond': patti(0, 46, '#0d0a08'); ghoom(16, 26, lambda i: B.gol(0, 0, 7, [T, G, R, N][i % 4])); ghoom(36, 20, lambda i: B.lakeer([(-6, 0), (6, 0)], M, 4)); rek(48, 4, T)
    elif k == 'pahari': patti(0, 40, '#7a2230'); patti(40, 9, T); patti(49, 16, '#22305c'); patti(65, 5, T); ghoom(20, 62, lambda i: ([B.gol(9*math.cos(a), 9*math.sin(a), 5, '#f0c0c4') for a in [j*TAU/5 for j in range(5)]], B.gol(0, 0, 4, T), B.lakeer([(14, 0), (46, 0)], '#d9b45a', 2.4))); ghoom(57, 18, lambda i: B.gol(0, 0, 2.6, M))
    elif k == 'tanjore': patti(0, 88, '#7a5210'); patti(6, 76, T); rek(6, 3); rek(82, 3); patti(26, 34, st['laal']); rek(26, 3); rek(60, 3); ghoom(43, 48, lambda i: (B.shape(lambda c: (c.new_sub_path(), c.arc(0, 0, 11, 0, TAU)), T, .6), B.gol(0, 0, 6, [M, G][i % 2]))); ghoom(16, 24, lambda i: B.gol(0, 0, 5, M)); ghoom(71, 24, lambda i: B.gol(0, 0, 5, [R, G][i % 2]))
    elif k == 'manch':
        B.shape(dibba(-9, H-120, W+18, 140), '#6b4423', 1); [B.lakeer([(x, H-118), (x, H)], '#2b120a', 4) for x in range(60, W, 120)]
        for sx, x0 in ((1, 0), (-1, W)): B.shape(lambda c: (c.move_to(x0-sx*9, -9), c.line_to(x0+sx*120, -9), c.curve_to(x0+sx*138, 500, x0+sx*30, 860, x0+sx*54, H-110), c.line_to(x0-sx*9, H-110), c.close_path()), R, 1); [B.lakeer([(x0+sx*q, 0), (x0+sx*q*.62, H-120)], '#7a0a1c', 5, a=.7) for q in (26, 58, 90)]
        n = 9; [B.shape(lambda c, i=i: (c.move_to(i*W/n, -9), c.line_to(i*W/n, 96), c.curve_to(i*W/n+20, 160, (i+1)*W/n-20, 160, (i+1)*W/n, 96), c.line_to((i+1)*W/n, -9), c.close_path()), [R, T][i % 2], .9) for i in range(n)]; [B.gol((i+.5)*W/n, 150, 9, T) for i in range(n)]; B.shape(dibba(-9, -9, W+18, 48), T, .8)
    elif k == 'panel': patti(0, 34, '#f6ecd6'); rek(38, 9, '#1c1712')
    elif k == 'parda': patti(0, 34, '#2a1408'); rek(36, 5, '#7a4a1a')
    elif k == 'mehraab':
        A = mehraab(B, 74, W-74, 70, H+20, None, None); c.new_path(); c.set_fill_rule(ca.FILL_RULE_EVEN_ODD); c.rectangle(-9, -9, W+18, H+18); A(c); c.close_path(); B.ink('#07080f', .93); c.fill(); c.set_fill_rule(ca.FILL_RULE_WINDING); [(c.new_path(), A(c), B.ink(T, a), c.set_line_width(w), c.stroke()) for w, a in ((14, .16), (4, .95))]; [diya(B, x, y, .8) for x, y in ((40, 300), (W-40, 300))]; [B.lakeer([(x, 0), (x, 254)], T, 2) for x in (40, W-40)]
    return B.arr()
# ------------------------------------------------------------------ aakhri rang
class Aakhri:
    def __init__(s, st, w, h):
        s.k = st['tex']; s.st = st; r = np.random.default_rng(4); n = r.normal(0, 1, (h, w)).astype(np.float32); z = w/1080; f = cv2.GaussianBlur(n, (0, 0), 1.2*z)*2.2; big = cv2.resize(r.normal(0, 1, (h//int(90*z+1)+3, w//int(90*z+1)+3)).astype(np.float32), (w, h), interpolation=cv2.INTER_CUBIC); y, x = np.mgrid[0:h, 0:w].astype(np.float32)
        d = np.sqrt(((x-w/2)/(w*.75))**2+((y-h/2)/(h*.68))**2); vig = 1-np.clip(d-.5, 0, 1)**1.6*{'chhaya': 1.5, 'roshni': 1.1, 'lakdi': .9, 'mitti': .5}.get(s.k, .35); t = 1+f*{'mitti': .05, 'halftone': .02, 'watercolor': .010}.get(s.k, .022)+big*{'mitti': .06, 'kaagaz': .022, 'watercolor': .03, 'halftone': .03}.get(s.k, .012)
        if s.k == 'kapda': t += .018*np.sign(np.sin(x*2.2/z))*np.sign(np.sin(y*2.2/z))
        m = np.clip(t*vig, 0, 1.12)/1.12; s.m = cv2.merge([(m*255).astype(np.uint8)]*3)
        if s.k == 'halftone': p = 9*z; a = .5; u, v = (x*math.cos(a)+y*math.sin(a))/p, (-x*math.sin(a)+y*math.cos(a))/p; s.dot = ((np.sin(u*TAU)*np.sin(v*TAU))*127+128).astype(np.uint8)
        if s.k == 'watercolor': g = .62*cv2.resize(r.normal(0, 1, (h//int(26*z+1)+3, w//int(26*z+1)+3, 2)).astype(np.float32), (w, h), interpolation=cv2.INTER_CUBIC); s.mx, s.my = cv2.convertMaps(x+g[..., 0]*4.2*z, y+g[..., 1]*4.2*z, cv2.CV_16SC2); e = np.minimum(np.minimum(x, w-x), np.minimum(y, h-y))/z+g[..., 0]*13; s.edge = cv2.merge([(np.clip((e-26)/26, 0, 1)*255).astype(np.uint8)]*3)
        s.x = x if s.k in ('sona',) else None; s.y = y if s.k in ('sona',) else None
    def lagao(s, img, t):
        k = s.k; h, w = img.shape[:2]
        if k == 'watercolor': img = cv2.remap(img, s.mx, s.my, cv2.INTER_LINEAR); b = cv2.GaussianBlur(cv2.resize(img, (w//4, h//4), interpolation=cv2.INTER_AREA), (0, 0), 2.4*w/1080); b = cv2.resize(b, (w, h)); img = cv2.addWeighted(img, 1.28, b, -.28, 0); img = cv2.add(cv2.multiply(img, s.edge, scale=1/255.), cv2.bitwise_not(s.edge))
        if k == 'halftone': g = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY); m = cv2.compare(cv2.addWeighted(g, .8, s.dot, .42, -8), 92, cv2.CMP_LT); img = cv2.subtract(img, cv2.merge([cv2.convertScaleAbs(m, alpha=.10)]*3))
        if k == 'sona':
            q = cv2.resize(img, (w//2, h//2), interpolation=cv2.INTER_AREA); m = cv2.inRange(q, (20, 120, 170), (130, 225, 255)); m = cv2.resize(cv2.GaussianBlur(m, (0, 0), 1.2), (w, h)); p = ((s.x+s.y*.6)/w-(t*.42 % 2.6)*1.0+.3); band = np.exp(-(p*9)**2); img = cv2.add(img, cv2.merge([cv2.multiply(m, (band*150).astype(np.uint8), scale=1/255.)]*3))
        if k in ('roshni', 'sona', 'chhaya'):
            q = cv2.resize(img, (w//6, h//6), interpolation=cv2.INTER_AREA); q = cv2.subtract(q, (70, 70, 70, 0)) if k != 'sona' else cv2.subtract(q, (120, 120, 120, 0)); q = cv2.GaussianBlur(q, (0, 0), 13*w/1080); img = cv2.addWeighted(img, 1, cv2.resize(q, (w, h)), {'roshni': .95, 'sona': .3, 'chhaya': .32}[k], 0)
        f = 1.12*(1+(.035*math.sin(t*11)+.02*math.sin(t*23.7) if k in ('chhaya', 'roshni', 'lakdi') else 0)); return cv2.multiply(img, s.m, scale=f/255.)
# ------------------------------------------------------------------ chalti cheezein
def glow(img, x, y, r, col, a):
    r = max(3, int(r)); y0, y1, x0, x1 = max(0, int(y)-r), min(img.shape[0], int(y)+r), max(0, int(x)-r), min(img.shape[1], int(x)+r)
    if x1 <= x0 or y1 <= y0: return
    yy, xx = np.ogrid[y0:y1, x0:x1]; g = np.clip(1-np.sqrt((xx-x)**2+(yy-y)**2)/r, 0, 1).astype(np.float32)**2*a; b = np.float32([v*255 for v in rgb(col)[::-1]]); v = img[y0:y1, x0:x1].astype(np.float32); img[y0:y1, x0:x1] = (255-(255-v)*(1-g[..., None]*b/255)).astype(np.uint8)
CHALTI = ('phool', 'diye', 'taare', 'chingaari', 'panchhi', 'baarish', 'bijli', 'kiran')
def chalti(B, L, t, D, seed):
    st, c = B.st, B.c; r = random.Random(seed); ms = st['tex'] == 'mitti'; W_ = '#ffffff'
    if 'phool' in L:
        for i in range(26): x, v, p, z = r.uniform(0, W), r.uniform(120, 260), r.random(), r.uniform(.7, 1.4); y = (p*H+t*v) % (H+80)-40; xx = x+44*math.sin(t*1.3+i); c.save(); c.translate(xx, y); c.rotate(t*(1+p)+i); c.scale(z, z*(.4+.6*abs(math.cos(t*2+i)))); B.shape(lambda c: (c.move_to(0, -13), c.curve_to(12, -8, 10, 8, 0, 13), c.curve_to(-10, 8, -12, -8, 0, -13), c.close_path()), W_ if ms else [st['laal'], st['sona'], mel(st['laal'], W_, .5)][i % 3], .32); c.restore()
    if 'panchhi' in L:
        for i in range(7): q = (t*.07+i*.035+.1) % 1.25-.12; x = q*W; y = 330+(abs(i-3))*34-90*math.sin(q*2.4); f = 17*math.sin(t*9+i); B.lakeer([(x-26, y-f), (x-11, y-f*.2-5), (x, y+4), (x+11, y-f*.2-5), (x+26, y-f)], W_ if ms else (st['line'] or '#7a6a80'), 5)
    if 'taare' in L:
        for i in range(34): x, y, z = r.uniform(0, W), r.uniform(60, 980), r.uniform(5, 12); a = .25+.75*abs(math.sin(t*r.uniform(.8, 2.2)+i)); c.save(); c.translate(x, y); B.ink(W_ if ms else '#fff3c8', a); c.new_path(); [c.line_to(z*(1 if k % 2 == 0 else .3)*math.cos(k*TAU/8), z*(1 if k % 2 == 0 else .3)*math.sin(k*TAU/8)) for k in range(8)]; c.fill(); c.restore()
    if 'chingaari' in L:
        for i in range(44): x, v, p, z = r.uniform(0, W), r.uniform(60, 210), r.random(), r.uniform(2, 6); y = H*.95-((p*H+t*v) % (H*.95)); B.gol(x+26*math.sin(t*1.7+i), y, z, W_ if ms else ['#ffcf6a', '#ff9a3c', '#fff0c0'][i % 3], .35+.6*abs(math.sin(t*2.3+i)))
    if 'diye' in L: [diya(B, 128+i*(W-256)/6, GY+84+(i % 2)*10, 1.1, t+i) for i in range(7)]
    if 'baarish' in L: B.ink(W_ if ms else mel(st['paani'], W_, .6), .7); c.set_line_width(3); c.new_path(); [(c.move_to(x, y), c.line_to(x-9, y+46)) for x, y in [((r.uniform(0, W+60)-t*90*q) % (W+60), (r.uniform(0, H)+t*(1100+500*q)) % H) for q in [r.random() for _ in range(90)]]]; c.stroke()
CHEEZ = ('agni', 'kalash', 'shankh', 'ghanti', 'kamal', 'chakra', 'gada', 'trishul', 'pustak', 'sinhasan', 'naav', 'shivling', 'patthar', 'diya', 'talwar', 'suraj')
def cheez(B, n, x, y, z, t, K):
    st, c = B.st, B.c; T, R, M = st['sona'], st['laal'], st['malai']; ms = st['tex'] == 'mitti'; c.save(); c.translate(x, y); c.scale(z, z)
    if n == 'agni':
        B.shape(lambda c: (c.move_to(-86, 0), c.line_to(-66, 58), c.line_to(66, 58), c.line_to(86, 0), c.close_path()), mel(st['patthar'], '#7a3a1a', .4) if not ms else None, 1, 1 if not ms else None); B.shape(dibba(-96, -18, 192, 22), T, .8)
        for k, (w, h, col) in enumerate(((62, 190, R), (44, 140, T), (24, 84, M))): a = math.sin(t*(7+k)+k)*12; b = math.sin(t*(9.3+k)+2)*10; B.shape(lambda c: (c.move_to(-w, -14), c.curve_to(-w*1.25, -h*.38, -w*.2+b, -h*.5, -w*.32+a, -h*.86), c.curve_to(w*.1, -h*.66, -w*.02+b, -h*1.02, w*.2+a, -h*1.12), c.curve_to(w*.12, -h*.72, w*1.3, -h*.5, w, -14), c.close_path()), col if not ms else W_white, .55 if k == 0 else 0)
    elif n == 'sinhasan': B.shape(lambda c: (c.move_to(-130, 20), c.line_to(-150, -300), c.curve_to(-90, -400, -40, -380, 0, -452), c.curve_to(40, -380, 90, -400, 150, -300), c.line_to(130, 20), c.close_path()), T, 1); B.shape(lambda c: (c.move_to(-98, 0), c.line_to(-112, -270), c.curve_to(-60, -340, -30, -330, 0, -372), c.curve_to(30, -330, 60, -340, 112, -270), c.line_to(98, 0), c.close_path()), R, .8, 1); B.shape(dibba(-176, -6, 352, 46), T, 1); [B.shape(lambda c, d=d: (c.new_sub_path(), c.arc(d*160, -30, 26, 0, TAU)), T, .8) for d in (-1, 1)]; [B.shape(dibba(d*140-22, 40, 44, 70), T, .9) for d in (-1, 1)]
    elif n == 'naav': c.rotate(math.sin(t*1.3)*.035); B.shape(lambda c: (c.move_to(-230, -40), c.curve_to(-150, 60, 150, 60, 230, -40), c.curve_to(250, -80, 262, -96, 280, -110), c.curve_to(260, 90, -260, 90, -280, -110), c.curve_to(-262, -96, -250, -80, -230, -40), c.close_path()), mel(st['tana'], T, .25), 1, 1)
    elif n == 'shankh': B.shape(lambda c: (c.move_to(-86, 20), c.curve_to(-60, -56, 10, -70, 56, -40), c.curve_to(96, -14, 80, 40, 30, 48), c.curve_to(-10, 54, -50, 40, -86, 20), c.close_path()), M, 1); [B.shape(lambda c, i=i: (c.move_to(4+i*20, -56+i*4), c.curve_to(26+i*18, -20, 24+i*16, 20, 0+i*20, 48)), None, .6) for i in range(3)]; B.shape(lambda c: (c.move_to(-86, 20), c.curve_to(-40, 6, 0, 10, 26, 24), c.curve_to(-10, 36, -50, 34, -86, 20), c.close_path()), mel(R, '#ffffff', .5), .6)
    elif n == 'ghanti': c.rotate(math.sin(t*3.2)*.2); B.lakeer([(0, -500), (0, -70)], T, 7); B.shape(lambda c: (c.move_to(-16, -76), c.curve_to(-52, -60, -44, 0, -76, 40), c.line_to(76, 40), c.curve_to(44, 0, 52, -60, 16, -76), c.close_path()), T, 1); B.shape(dibba(-84, 36, 168, 16), mel(T, '#000000', .15), .8); B.shape(lambda c: (c.new_sub_path(), c.arc(math.sin(t*3.2+1)*16, 66, 15, 0, TAU)), mel(T, '#000000', .2), .8)
    elif n == 'shivling':
        P = '#39343c' if not ms else W_white; P = mel(P, '#ffffff', .32) if st['tex'] == 'watercolor' else P; Q = mel(P, '#ffffff', .17) if not ms else W_white; B.shape(dibba(-112, 40, 224, 30), Q, 1); B.shape(dibba(-80, 4, 160, 40), P, 1); B.shape(lambda c: (c.move_to(-146, -14), c.curve_to(-146, -40, -96, -44, 0, -44), c.curve_to(96, -44, 140, -40, 156, -30), c.line_to(226, -20), c.line_to(226, 0), c.line_to(156, 6), c.curve_to(120, 20, -130, 20, -146, -14), c.close_path()), Q, 1); B.shape(lambda c: (c.move_to(-58, -42), c.line_to(-58, -146), c.curve_to(-58, -222, 58, -222, 58, -146), c.line_to(58, -42), c.close_path()), P, 1)
        [B.lakeer([(-33, -158+i*15), (33, -158+i*15)], '#ffffff' if not ms else '#6e3a22', 6) for i in range(3)]; B.gol(0, -143, 8, R if not ms else '#6e3a22'); [B.gol(-58+i*14.5, -74+16*math.sin(i*math.pi/8), 9, [T, M][i % 2] if not ms else '#6e3a22') for i in range(9)]
    elif n == 'patthar': B.shape(lambda c: (c.move_to(-110, 40), c.curve_to(-130, -40, -60, -110, 10, -100), c.curve_to(90, -100, 130, -20, 112, 40), c.close_path()), mel(st['door'], '#6a6a6a', .5) if not ms else None, 1, 1)
    elif n == 'suraj': mandal(B, 0, 0, 130)
    elif n in ('kamal',): kamal(B, 0, 0, 90)
    elif n == 'diya': diya(B, 0, 0, 2.4, t)
    elif n == 'chakra': c.translate(0, 0); c.rotate(t*4); K.cheez(B, 'chakra', 0, 44)
    else: K.cheez(B, n, 0, 0)
    c.restore()
W_white = '#ffffff'
# ------------------------------------------------------------------ scene aur reel
class Scene:
    def __init__(s, d, st, z, i):
        s.d, s.st, s.z, s.i = d, st, z, i; s.a, s.b = d['t']; s.J = Jagah(d.get('jagah', 'mandir'), st, z, d.get('seed', i+1), d.get('suraj')); s.w, s.h = int(round(W*z)), int(round(H*z)); s.K = [(k, Kirdaar(k['naam'], st, z*k.get('size', 1.32), k.get('_no', j), k.get('rang'), k.get('haath'))) for j, k in enumerate(d.get('kirdaar', []))]; s.X = Kirdaar('raja', st, z)
        for n in d.get('chalti', []):
            if n not in CHALTI: raise SystemExit(f'chalti: "{n}" nahi hai. Ye hain: '+', '.join(CHALTI))
        for q in d.get('cheez', []):
            if q['naam'] not in CHEEZ: raise SystemExit(f'cheez: "{q["naam"]}" nahi hai. Ye hain: '+', '.join(CHEEZ))
    bolta = None
    def cam(s, d, u, t):
        """gehraai ke hisaab se har parat alag chalti hai"""
        m = s.d.get('camera', 'push'); a = s.d.get('amount', .1); e = smooth(u)*.6+u*.4; fx, fy = s.d.get('focus', [.5, .5]); z, dx, dy = 1., 0., 0.
        if m == 'push': z = 1+a*e
        elif m == 'pull': z = 1+a*(1-e)
        elif m in ('left', 'right'): dx = (e-.5)*a*W*1.2*(-1 if m == 'right' else 1)
        elif m in ('up', 'down'): dy = (e-.5)*a*W*.9*(-1 if m == 'down' else 1)
        q = .25+.95*d; return 1+(z-1)*q, dx*q, dy*q, fx*W, fy*H
    def par(s, img, src, d, u, t, x=0, y=0, opaque=False):
        z, dx, dy, fx, fy = s.cam(d, u, t); k = s.z; M = np.float32([[z, 0, ((x-fx)*z+fx+dx)*k], [0, z, ((y-fy)*z+fy+dy)*k]]); 
        if opaque: return cv2.warpAffine(src[..., :3], M, (s.w, s.h), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
        X0, Y0 = int(math.floor(M[0, 2])), int(math.floor(M[1, 2])); w2, h2 = int(src.shape[1]*z)+3, int(src.shape[0]*z)+3; ax, ay, bx, by = max(0, X0), max(0, Y0), min(s.w, X0+w2), min(s.h, Y0+h2)
        if bx <= ax or by <= ay: return img
        M[0, 2] -= ax; M[1, 2] -= ay; o = cv2.warpAffine(src, M, (bx-ax, by-ay), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT); return over(img, o, ax, ay)
    def frame(s, T, e=0.):
        d = s.d; t = T-s.a; u = max(0, min(1, t/(s.b-s.a))); img = None
        for im, g in s.J.L: img = s.par(None, im, g, u, t, -PAD, -PAD, True) if img is None else s.par(img, im, g, u, t, -PAD, -PAD)
        C = d.get('cheez', []); 
        if [c for c in C if c.get('peeche')]: img = s.parat(img, [c for c in C if c.get('peeche')], [], t, u)
        for k, K in s.K:
            P = k.get('pose', 'khada'); P = [[P, 0]] if isinstance(P, str) else P; j = max([i for i, p in enumerate(P) if p[1] <= t] or [0]); q = min(1, (t-P[j][1])/.5) if j else 1.
            f = K.frame(t, P[j][0], P[j-1][0] if j else None, q, (e if k.get('bole') and (k['bole'] is True or s.bolta is None or s.bolta(k['bole'], T)) else 0.), k.get('baitha', False), k.get('jhuk', 0.)); 
            if k.get('mukh') == 'baayein': f = f[:, ::-1].copy()
            sz = k.get('size', 1.32); bach = .78 if K.k.get('bachcha') else 1.; x = k.get('x', .5)*W-K.CX*sz if k.get('mukh') != 'baayein' else k.get('x', .5)*W-(K.WW-K.CX)*sz; foot = 292*bach if not k.get('baitha') else 92*bach; y = GY+34+k.get('y', 0)*H-(K.CY+foot)*sz; kab = k.get('kab', 0.); v = smooth((t-kab)/.7) if k.get('aana') else 1.; A = k.get('aana')
            if t < kab and A: continue
            if A in ('baayein', 'daayein'): x += (1-v)*(-900 if A == 'baayein' else 900); y -= abs(math.sin(v*math.pi*3))*16*(v < 1)
            elif A == 'upar': y -= (1-v)*1400
            elif A == 'neeche': y += (1-v)*1200
            elif A == 'roshni' and v < 1: glow(img, (x+K.CX*sz)*s.z, (y+K.CY*sz)*s.z, 700*s.z*(1-v*.5), '#ffe9a8', 1-v*.6); f = cv2.convertScaleAbs(f, alpha=v)
            if k.get('udta'): y += math.sin(t*1.4)*18
            img = s.par(img, f, .66, u, t, x, y)
            if s.st['motion'] > 1.5: s.dhaage(img, K, k, x, y, sz, u, t)
        F = [c for c in C if not c.get('peeche')]; L = d.get('chalti', [])
        if F or [n for n in L if n not in ('kiran', 'bijli')]: img = s.parat(img, F, L, t, u)
        if 'kiran' in L: s.kiran(img, t)
        if 'bijli' in L: q = min([(t-z) % 99 for z in ((s.b-s.a)*.22, (s.b-s.a)*.6)]); img = cv2.convertScaleAbs(img, alpha=1+1.3*math.exp(-q*8), beta=70*math.exp(-q*9)) if q < .7 else img
        return img
    def dhaage(s, img, K, k, x, y, sz, u, t):
        """kathputli ke dhaage, manch ke upar tak"""
        z, dx, dy, fx, fy = s.cam(.66, u, t); m = k.get('mukh') == 'baayein'
        for px, py in K.dhaage: X = x+((K.WW-K.CX-px) if m else (K.CX+px))*sz; Y = y+(K.CY+py)*sz; X, Y = (X-fx)*z+fx+dx, (Y-fy)*z+fy+dy; cv2.line(img, (int(X*s.z*8), int(Y*s.z*8)), (int((X+(540-X)*.05)*s.z*8), 0), (206, 226, 238), max(1, int(2*s.z)), cv2.LINE_AA, 3)
    def parat(s, img, C, L, t, u):
        B = Kalam(W, H, s.st, s.z)
        for q in C:
            k = q.get('kab', 0.)
            if t < k: continue
            v = smooth((t-k)/.45) if k else 1.; cheez(B, q['naam'], q.get('x', .5)*W, GY+20+q.get('y', 0)*H, q.get('size', 1.)*(.4+.6*v if v < 1 else 1), t, s.X)
        chalti(B, L, t, s.b-s.a, s.i) if L else None; return s.par(img, B.arr(), .8 if L else .66, u, t)
    def kiran(s, img, t):
        h, w = img.shape[0]//4, img.shape[1]//4; m = np.zeros((h, w), np.uint8)
        for i in range(7): a = .25+i*.42+.05*math.sin(t*.5+i); cv2.fillConvexPoly(m, np.int32([(w*.5+math.cos(a)*10, -20), (w*.5+math.cos(a)*h*1.3-14, -20+math.sin(a)*h*1.3), (w*.5+math.cos(a)*h*1.3+22, -20+math.sin(a)*h*1.3)]), int(46+18*math.sin(t*1.3+i)))
        m = cv2.resize(cv2.GaussianBlur(m, (0, 0), 6), (img.shape[1], img.shape[0])); c = [v for v in rgb('#ffe2a0')[::-1]]; cv2.add(img, cv2.merge([cv2.convertScaleAbs(m, alpha=v) for v in c]), img)
class Reel:
    ambience = None
    def __init__(s, path, half=False):
        s.base = os.path.dirname(os.path.abspath(path)); s.r = r = json.load(open(path, encoding='utf-8')); s.z = .5 if half else 1.; s.W, s.H = int(W*s.z), int(H*s.z); s.fps = r.get('fps', 24); s.sc = r['scenes']; s.dur = s.sc[-1]['t'][1]; s.parts = [tuple(d['t']) for d in s.sc]; s.cur = None; last = 0; s.Y = {}; kaun = {}
        for i, d in enumerate(s.sc):
            if abs(d['t'][0]-last) > .05: print(f'dhyan dein: scene {i+1} ka shuru aur pichhle ka ant nahi milta')
            last = d['t'][1]; dekha = {}
            for q in d.get('kirdaar', []):   # wahi kirdaar, poori reel mein wahi kapde
                n = q['naam']; dekha[n] = dekha.get(n, 0)+1; key = q.get('id') or f'{n}{dekha[n]}'; q['_no'] = kaun.setdefault(key, len(kaun))
            if d.get('style', r.get('style', 'pattachitra')) not in STYLE: raise SystemExit('style in mein se: '+', '.join(STYLE))
        s.lines, s.c = cap.taiyaar(r, s.base, s.W, s.H*caption_y(r), s.W*r.get('caption_size', .108), s.parts, .78 if r.get('border', True) else .88); s._z = None
    def files(s, i): return [os.path.join(s.base, s.r['audio'])] if s.r.get('audio') else []
    def zor(s, T):
        if not any(k.get('bole') for d in s.sc for k in d.get('kirdaar', [])): return 0.
        if not s.r.get('audio'): return max(0, math.sin(T*11)*.6+math.sin(T*17.3)*.4)
        if s._z is None: import awaaz as aw; s._z = aw.zor(os.path.join(s.base, s.r['audio']), s.fps, int(s.dur*s.fps)+2)
        return float(s._z[max(0, min(len(s._z)-1, int(round((T-s.r.get('awaaz_shuru', 0))*s.fps))))])
    def bolta(s, kaun, T): return any(l.get('kaun') == kaun and l['start']-.05 <= T <= l['end']+.1 for l in s.lines)
    def style(s, n):
        if n not in s.Y: st = STYLE[n]; s.Y[n] = (st, kinara(st, s.z) if s.r.get('border', True) and st['border'] != 'kinara' else None, Aakhri(st, s.W, s.H))
        return s.Y[n]
    def frame(s, T):
        k = next((i for i, d in enumerate(s.sc) if d['t'][0] <= T < d['t'][1]), len(s.sc)-1); d = s.sc[k]; st, B, A = s.style(d.get('style', s.r.get('style', 'pattachitra')))
        if s.cur is None or s.cur[0] != k: s.cur = (k, (s.khud(d['khud']) if d.get('khud') else Scene)(d, st, s.z, k)); s.cur[1].bolta = s.bolta
        img = s.cur[1].frame(T, s.zor(T)); over(img, B) if B is not None else None; img = A.lagao(img, T); a = min(1, (T+.12)/.3)*min(1, max(0, s.dur-T)/.35); t = T-d['t'][0]
        if k and t < .1 and st['tex'] not in ('mitti',): img = cv2.addWeighted(img, .7+3*t, np.full_like(img, 255 if st['tex'] == 'watercolor' else 236), max(0, .3-3*t), 0)
        if a < 1: img = cv2.convertScaleAbs(img, alpha=max(0, a))
        cap.draw_all(s.c, img, T, s.lines)
        dk = sum(rgb(st['aas'][0])) > 1.9; m = (.105, .058) if B is not None and st['border'] not in ('saada', 'panel', 'parda') else (.06, .04)
        if watermark(s.r): cap.watermark(img, watermark(s.r), .62, mg=m, dark=dk)
        if series_label(s.r): cap.watermark(img, series_label(s.r), .7, True, m, dk)
        return img
    def khud(s, n): m, c = n.split(':'); sys.path.insert(0, s.base); import importlib; return getattr(importlib.import_module(m), c)
if __name__ == '__main__': chalao(Reel, os.path.abspath(__file__), __doc__)
