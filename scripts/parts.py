"""Taiyaar aakaar: pahaad, ped, ghar, dakiya, laalten"""
from chhaya import *

def ridge(w, h, base, amp, seed, rough=1., n=26):
    r = random.Random(seed); ph = [r.uniform(0, 6.28) for _ in range(5)]
    f = lambda x: base+amp*(.55*math.sin(x/w*6.28*1+ph[0])+.3*math.sin(x/w*6.28*2+ph[1])+.15*math.sin(x/w*6.28*5+ph[2]))
    pts = []
    for i in range(n+1):
        x = w*i/n; pts.append((x, f(x)+r.uniform(-1, 1)*amp*.12*rough))
    pts[-1] = (w, pts[0][1]); return pts, f

def fill_ridge(c, pts, h):
    c.move_to(-5, h+5); [c.line_to(*p) for p in pts]; c.line_to(pts[-1][0]+5, h+5); c.close_path(); c.fill()

def pine(c, x, base, h, seed=0):
    r = random.Random(seed); n = 7; c.rectangle(x-h*.018, base-h*.12, h*.036, h*.14); c.fill()
    for i in range(n):
        t = i/(n-1); y0 = base-h*.08-h*.84*t; ww = h*.21*(1-t*.86); hh = h*.24*(1-t*.35)
        L = [(x, y0-hh)]
        for k in range(1, 5): L.append((x+ww*k/4*(1+r.uniform(-.08, .08)), y0-hh+hh*k/4+(4 if k % 2 else -1)*h/300))
        L.append((x+ww*.55, y0-hh*.02)); L.append((x+ww*.2, y0+hh*.08)); L.append((x-ww*.25, y0-hh*.01))
        for k in range(4, 0, -1): L.append((x-ww*k/4*(1+r.uniform(-.08, .08)), y0-hh+hh*k/4+(4 if k % 2 else -1)*h/300))
        poly(c, L); c.fill()

def bare_tree(c, x, y, L, ang, wd, seed, depth=0, bend=0.):
    r = seed if isinstance(seed, random.Random) else random.Random(seed)
    if depth > 7 or L < 7: return
    x2, y2 = x+math.cos(ang)*L, y+math.sin(ang)*L; mx, my = (x+x2)/2+r.uniform(-.12, .12)*L, (y+y2)/2+r.uniform(-.08, .08)*L
    n = 7; px, py = x, y
    for i in range(1, n+1):
        t = i/n; qx = (1-t)**2*x+2*(1-t)*t*mx+t*t*x2; qy = (1-t)**2*y+2*(1-t)*t*my+t*t*y2
        c.set_line_width(max(.8, wd*(1-.34*t))); c.move_to(px, py); c.line_to(qx, qy); c.stroke(); px, py = qx, qy
    k = 2 if r.random() < .72 else 3
    for i in range(k):
        a = ang+(i-(k-1)/2)*r.uniform(.55, .95)+r.uniform(-.18, .18)+bend; a = a*.93+(-math.pi/2)*.07
        bare_tree(c, x2, y2, L*r.uniform(.66, .84), a, wd*.64, r, depth+1, bend)

def grass(c, x0, x1, fy, seed, hmin=8, hmax=26, step=6):
    r = random.Random(seed); x = x0
    while x < x1:
        y = fy(x) if callable(fy) else fy; hh = r.uniform(hmin, hmax); b = r.uniform(-.5, .5)*hh
        c.move_to(x-1.8, y+4); c.curve_to(x-1, y-hh*.5, x+b*.4, y-hh*.8, x+b, y-hh); c.curve_to(x+b*.5+1.5, y-hh*.6, x+1.5, y-hh*.3, x+2.2, y+4); c.close_path(); c.fill(); x += r.uniform(.4, 1.6)*step

def hut(c, x, b, w, h, seed=0):
    """pahaadi ghar: salate ki dhalwaan chhat"""
    r = random.Random(seed); c.rectangle(x, b-h, w, h+30); c.fill(); o = w*.17; rh = h*.72
    poly(c, [(x-o, b-h+4), (x+w*.2, b-h-rh), (x+w*.82, b-h-rh+r.uniform(-3, 3)), (x+w+o, b-h+4), (x+w+o-3, b-h+10), (x-o+3, b-h+10)]); c.fill()
    c.rectangle(x+w*.66, b-h-rh-h*.22, w*.09, h*.4); c.fill()

def lantern(c, x, y, s=1., part='frame'):
    """x,y: kunde ka sira"""
    if part == 'frame':
        c.set_line_width(2.6*s); c.arc(x, y+13*s, 13*s, math.pi, 2*math.pi); c.stroke()
        c.set_line_width(2.4*s)
        for k in (-1, 1): c.move_to(x+13*s*k, y+13*s); c.curve_to(x+21*s*k, y+28*s, x+21*s*k, y+46*s, x+13*s*k, y+62*s); c.stroke()
        poly(c, [(x-7*s, y+14*s), (x+7*s, y+14*s), (x+11*s, y+24*s), (x-11*s, y+24*s)]); c.fill()
        c.rectangle(x-4*s, y+8*s, 8*s, 7*s); c.fill()
        poly(c, [(x-13*s, y+57*s), (x+13*s, y+57*s), (x+17*s, y+71*s), (x-17*s, y+71*s)]); c.fill()
        c.set_line_width(1.5*s); c.move_to(x-12*s, y+40*s); c.line_to(x+12*s, y+40*s); c.stroke()
    else:
        blob(c, [(x-9*s, y+25*s), (x+9*s, y+25*s), (x+13*s, y+41*s), (x+9*s, y+57*s), (x-9*s, y+57*s), (x-13*s, y+41*s)]); c.fill()

def ik(hx, hy, fx, fy, a, b, side=1):
    d = max(1e-3, min(a+b-.5, math.hypot(fx-hx, fy-hy))); base = math.atan2(fy-hy, fx-hx)
    k = math.acos(max(-1, min(1, (a*a+d*d-b*b)/(2*a*d)))); an = base-side*k; return hx+math.cos(an)*a, hy+math.sin(an)*a

def limb(c, p, q, w0, w1):
    a = math.atan2(q[1]-p[1], q[0]-p[0])+math.pi/2; s, k = math.cos(a), math.sin(a)
    poly(c, [(p[0]+s*w0, p[1]+k*w0), (q[0]+s*w1, q[1]+k*w1), (q[0]-s*w1, q[1]-k*w1), (p[0]-s*w0, p[1]-k*w0)]); c.fill()
    c.arc(p[0], p[1], w0, 0, 7); c.fill(); c.arc(q[0], q[1], w1, 0, 7); c.fill()

def dakiya(c, ph, t, scale=1.):
    """side se chalta dakiya, muh daayin taraf. 0,0 = kulha. lautata hai laalten ka kunda"""
    c.save(); c.scale(scale, scale); TL, SL = 86, 88; bob = -abs(math.sin(ph))*5
    def foot(p):
        p %= 2*math.pi
        if p < math.pi: u = p/math.pi; return (44-88*u, 168-0)                       # zameen par
        u = (p-math.pi)/math.pi; return (-44+88*smooth(u), 168-26*math.sin(u*math.pi))  # hawa mein
    for off in (math.pi, 0):
        fx, fy = foot(ph+off); hx, hy = 0, bob; kx, ky = ik(hx, hy, fx, fy-10, TL, SL, 1)
        limb(c, (hx, hy), (kx, ky), 11, 7.5); limb(c, (kx, ky), (fx, fy-10), 7.5, 4.6)
        up = math.sin((ph+off) % (2*math.pi)-math.pi)*.35 if (ph+off) % (2*math.pi) > math.pi else 0
        c.save(); c.translate(fx, fy-8); c.rotate(up); blob(c, [(-9, -4), (4, -6), (18, -1), (29, -5), (24, 6), (6, 8), (-9, 8)], .5); c.fill(); c.restore()
    c.translate(0, bob); sw = math.sin(t*3.1)*5
    # peeche wala haath
    limb(c, (-6, -100), (-26, -58), 8.5, 6.5); limb(c, (-26, -58), (-6+sw*.4, -22), 6.5, 4)
    # lamba phata coat
    hem = [(33+sw*.25, 74), (24, 88), (17, 70), (8, 96), (-1, 74), (-11, 99), (-20+sw*.3, 78), (-33+sw*.6, 101), (-41+sw*.8, 74), (-58+sw*1.3, 88)]
    c.move_to(15, -121); c.curve_to(24, -104, 25, -78, 21, -50); c.curve_to(23, -10, 28, 30, *hem[0]); [c.line_to(*p) for p in hem[1:]]
    c.curve_to(-44+sw*.7, 40, -34, 0, -29, -44); c.curve_to(-40, -76, -34, -108, -8, -124); c.close_path(); c.fill()
    # thaila aur chitthiyan
    c.save(); c.translate(-30, -22); c.rotate(-.1+sw*.006); poly(c, [(-26, -16), (22, -20), (24, 26), (-24, 30)]); c.fill(); c.restore()
    # sir
    blob(c, [(-9, -118), (-20, -136), (-19, -157), (0, -168), (17, -163), (21, -153), (33, -142), (24, -139), (25, -133), (22, -130), (23, -122), (9, -115)], .42); c.fill()
    # topi
    c.move_to(-21, -153); c.curve_to(-28, -168, -25, -180, -10, -181); c.curve_to(6, -188, 23, -182, 24, -170); c.line_to(21, -159); c.line_to(37, -153); c.curve_to(33, -150, 24, -150, 14, -152); c.close_path(); c.fill()
    # aage wala haath, laalten taane
    hand = (74, -96+math.sin(t*2.2)*2.5); el = ik(6, -102, *hand, 44, 46, -1); limb(c, (6, -102), el, 9, 6.5); limb(c, el, hand, 6.5, 3.6)
    for k in range(3): c.set_line_width(2.4); c.move_to(*hand); c.line_to(hand[0]+6-k*3, hand[1]+9+k); c.stroke()
    c.restore(); return (hand[0]*scale, (hand[1]+bob+4)*scale)

def badal(w, h, seed):
    """patli patti wale kaagaz ke baadal"""
    s, c = canvas(w+20, h+20); r = random.Random(seed); y = h-6
    for i in range(4):
        ww = w*(1-.2*i)*r.uniform(.8, 1); hh = h/4.4; x = (w-ww)*r.uniform(.2, .8)+8; yy = y-hh*(i+1)
        c.new_sub_path(); c.arc(x+hh/2, yy+hh/2, hh/2, math.pi/2, 1.5*math.pi); c.arc(x+ww-hh/2, yy+hh/2, hh/2, -math.pi/2, math.pi/2); c.close_path(); c.fill()
    return arr(s)
