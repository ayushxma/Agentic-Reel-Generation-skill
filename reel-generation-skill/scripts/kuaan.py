"""kuaan.py: raat ka kuaan. Naya scene kaise banta hai, uska sabse achha namoona bhi yahi hai.

Apna scene: isi file ki copy apne kaam ke folder mein khud.py naam se rakho, class ka naam aur drawing badlo,
phir reel.json mein likho:  {"drishya": "khud:MeraScene", "t": [0, 4]}
Har scene ek class hai. __init__ mein wo cheezein ek baar banti hain jo hilti nahi, frame(t) mein wo jo hilti hain."""
from parts import *          # canvas, arr, paper, over, light, fog, blob, limb, bare_tree ...
import drishya
RIM = 800                    # kuen ki munder ki oonchai, 1280 mein se
class Kuaan:
    def __init__(s, o):
        s.o = o; s.L = drishya._raasta_build()                          # wahi chaand aur pahaad
        s1, c = canvas(W, H); r = random.Random(3)                      # patthar ka kuaan
        c.move_to(150, RIM); c.line_to(570, RIM); c.curve_to(566, 900, 556, 1010, 548, 1090); c.line_to(172, 1090); c.curve_to(164, 1010, 154, 900, 150, RIM); c.close_path(); c.fill()
        s.wall = paper(arr(s1), '#3a3f63', '#14162e', rim='#a9bdf5', rim_a=.7, shadow=(0, 6, 16, .6), y0=RIM, y1=1100, tex=9)
        s2, c = canvas(W, H); c.set_line_width(3.2)                     # pattharon ki daraarein
        for j in range(5):
            y = RIM+34+j*54; c.move_to(155+j*4, y); c.curve_to(300, y+r.uniform(-5, 5), 420, y+r.uniform(-5, 5), 565-j*4, y); c.stroke()
            for i in range(5): x = 190+i*82+(j % 2)*40; c.move_to(x, y); c.line_to(x+r.uniform(-5, 5), y+54); c.stroke()
        s.crack = paper(cv2.min(arr(s2), arr(s1)), '#0c0e22', shadow=None, tex=0)
        s3, c = canvas(W, H); poly(c, [(176, RIM), (196, RIM), (208, 420), (190, 420)]); c.fill(); poly(c, [(524, RIM), (544, RIM), (530, 420), (512, 420)]); c.fill(); poly(c, [(150, 436), (570, 418), (570, 398), (150, 414)]); c.fill(); c.arc(360, 446, 22, 0, 7); c.fill()
        s.pole = paper(arr(s3), '#1a1d3e', '#0b0d22', rim='#9fb4f0', rim_a=.7, light=(.6, -.6), shadow=(0, 8, 12, .5), y0=400, y1=RIM)
        s4, c = canvas(W, H); c.rectangle(128, RIM-18, 464, 34); c.fill(); s.lip = paper(arr(s4), '#4c5280', '#2a2e55', rim='#c4d3ff', rim_a=.8, shadow=(0, 8, 8, .6), y0=RIM-18, y1=RIM+16, tex=8)
        s5, c = canvas(W, H); fill_ridge(c, [(x, 1050+9*math.sin(x/60)) for x in range(0, 740, 20)], H); grass(c, 0, W, lambda x: 1050+9*math.sin(x/60), 9, 16, 54, 4); s.ground = paper(arr(s5), '#0a0f2b', '#04061a', rim='#8ea2e6', rim_a=.4, shadow=(0, -8, 16, .5), y0=1040, y1=H)
    def frame(s, t):
        L = s.L; img = L['sky'].copy(); over(img, L['c1'], 340-8*t, 300); over(img, L['h1'][:, 260:260+W]); over(img, L['h2'][:, 500:500+W]); fog(img, L['fog'], 60+t*22, 640, '#5b6fba', .32)
        over(img, s.pole); pull = smooth((t-.2)/1.3)                                             # rassi aur baalti
        a, c = canvas(W, H); c.set_line_width(4); x = 360+math.sin(t*2.6)*5; y = RIM+30-190*pull+(math.sin(t*31)*3 if t > 1.5 else 0); c.move_to(360, 446); c.line_to(x, y-40); c.stroke(); poly(c, [(x-34, y-40), (x+34, y-40), (x+26, y+24), (x-26, y+24)]); c.fill(); m = arr(a); m[RIM-10:] = 0
        over(img, paper(m, '#2b2440', '#151028', rim='#b8c8ff', rim_a=.7, light=(.5, -.8), shadow=None, y0=y-40, y1=y+30))
        up = smooth((t-2.0)/1.5)                                                                 # andar se uthta sir
        if up > 0:
            a, c = canvas(W, H); hy = RIM+150-222*up; blob(c, [(360, hy-92), (412, hy-70), (430, hy), (424, hy+120), (440, hy+260), (280, hy+260), (296, hy+120), (290, hy), (308, hy-70)], .5); c.fill(); m = arr(a); m[RIM-6:] = 0
            over(img, paper(m, '#0a0b1e', '#05060f', rim='#a9bdf5', rim_a=.55, light=(.4, -.8), shadow=None, tex=3)); e = smooth((t-2.9)/.16)*(0 if 3.45 < t < 3.55 else 1)
            if e > 0: [(light(img, 360+k*25, hy-14, 60, '#ffe14a', .75*e, 2.2), light(img, 360+k*25, hy-14, 12, '#fff7c0', e, 1.)) for k in (-1, 1)]
        over(img, s.wall); over(img, s.crack); over(img, s.lip); g = smooth((t-1.5)/.35)           # munder par ungliyan
        if g > 0:
            a, c = canvas(W, H)
            for hx in (232, 488):
                for i in range(4): fx = hx-27+i*18; q = max(0, min(1, (t-1.5-i*.07-(.25 if hx > 300 else 0))/.22)); limb(c, (fx, RIM-20), (fx+math.sin(i+hx)*2, RIM-20+52*q), 7.5, 5) if q > 0 else None
            over(img, paper(arr(a), '#8d93b8', '#4a4f78', rim='#eef2ff', rim_a=.6, light=(.4, -.8), shadow=(0, 7, 6, .75), y0=RIM-20, y1=RIM+36, tex=4))
        over(img, s.ground); fog(img, L['fog'], 500+t*40, 930, '#4c60ae', .34); return img
