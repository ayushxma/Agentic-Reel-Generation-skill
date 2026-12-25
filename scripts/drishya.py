"""drishya.py: taiyaar horror scenes. Har scene ek class hai: X(options).frame(t) -> tasveer
raasta, darwaaza, chitthi, khidki, jhoola, kuaan. Options scenes.md mein hain."""
from parts import *
import caption as cap
over4 = stack
GY = 890; MX, MY, MR = 392, 452, 214; FY = 846; EW, EH = 596, 392; X0, Y0, X1, Y1 = 128, 150, 592, 822
def lines_mask(s, size, hand=True): return cap.mask(s, size, 0, cap.FK if hand and cap._hindi(s) and all(c not in s for c in ',?!:') else None, 12)[0]
def put(dst, m, x, y, col, a=1.):
    h, w = m.shape; x, y = int(x), int(y); d = dst[y:y+h, x:x+w]; k = (m[:d.shape[0], :d.shape[1]].astype(np.float32)/255*a)[..., None]; d[..., :3] = (d[..., :3].astype(np.float32)*(1-k)+np.float32(bgr(col))*k).astype(np.uint8)
def _raasta_build():
    L = {}
    # chaand ke chaaron taraf kaagaz ke ghere
    base = np.zeros((H, W, 3), np.uint8); base[:] = bgr('#0b1130')
    rings = [(760, '#0e1538', '#121c49'), (600, '#142052', '#1b2a64'), (462, '#1c2c69', '#273b82'), (344, '#2c418a', '#3c54a1'), (268, '#5169b1', '#788dcc')]
    sky = cv2.merge([base, np.full((H, W), 255, np.uint8)]); sky = base
    for i, (R, a, b) in enumerate(rings):
        s, c = canvas(W, H); r = random.Random(20+i); n = 34
        blob(c, [(MX+math.cos(k/n*6.283)*R*(1+r.uniform(-.02, .02)), MY+math.sin(k/n*6.283)*R*(1+r.uniform(-.02, .02))) for k in range(n)]); c.fill()
        # gehra ghera bahar se kaata hua lage: andar roshni
        m = arr(s); sky = over(sky, paper(m, a, b, rim='#9fb2ee', rim_a=.32, light=(.3, .9), tex=3.2, shadow=(0, 0, 22, .0), y0=MY-R, y1=MY+R))
        # upar wali parat ki parchhai kinare ke andar
        inv = 255-m; sh = cv2.GaussianBlur(inv, (0, 0), 16).astype(np.float32)/255*(m.astype(np.float32)/255)*.55
        sky = (sky.astype(np.float32)*(1-sh[..., None])).astype(np.uint8)
    r = random.Random(3)
    for _ in range(46):
        x, y = r.uniform(0, W), r.uniform(0, 760)
        if math.hypot(x-MX, y-MY) > 350: light(sky, x, y, r.choice([3, 4, 6]), '#cfd9ff', r.uniform(.4, 1), 1.5)
    s, c = canvas(W, H); n = 60; blob(c, [(MX+math.cos(k/n*6.283)*MR, MY+math.sin(k/n*6.283)*MR) for k in range(n)]); c.fill(); m = arr(s)
    moon = paper(m, '#fdf0cc', '#e9c98c', rim='#ffffff', rim_a=.5, light=(-.4, -.8), tex=4.5, shadow=(0, 6, 20, .35), y0=MY-MR, y1=MY+MR).astype(np.float32)
    f = grain(W, H); big = cv2.GaussianBlur(np.random.default_rng(12).normal(0, 1, (H, W)).astype(np.float32), (0, 0), 30); big /= big.std()
    s, c = canvas(W, H); r = random.Random(9)
    for _ in range(13):
        a, d, q = r.uniform(0, 6.28), MR*math.sqrt(r.random())*.82, r.uniform(9, 40); blob(c, [(MX+math.cos(a)*d+math.cos(k/9*6.28)*q*r.uniform(.85, 1.1), MY+math.sin(a)*d+math.sin(k/9*6.28)*q*r.uniform(.8, 1.05)) for k in range(9)]); c.fill()
    cr = cv2.GaussianBlur(arr(s), (0, 0), 1.2).astype(np.float32)/255; dk = 1-cr*.085-np.clip(big, 0, 2)*.028
    moon[..., :3] *= dk[..., None]; L['moon'] = np.clip(moon, 0, 255).astype(np.uint8)
    light(sky, MX, MY, 470, '#54508a', .6, 1.6); L['sky'] = over(sky, L['moon'])
    # baadal
    L['c1'] = paper(badal(400, 96, 5), '#1a2763', '#131d4e', rim='#f3e2b0', rim_a=.55, light=(0, 1), shadow=(0, 8, 10, .35))
    L['c2'] = paper(badal(330, 78, 8), '#141e50', '#0f1840', rim='#c9d3f7', rim_a=.45, light=(0, 1), shadow=(0, 8, 10, .35))
    # pahaad (loop ke liye chaudai W2, dono kinare milte hain)
    W2 = 1440
    def far(seed, base, amp, top, bot, trees, th, huts=(), rim='#8ea0e0', ra=.4):
        s, c = canvas(W2+W, H); pts, f = ridge(W2, H, base, amp, seed); r = random.Random(seed)
        for k in (0, 1): c.save(); c.translate(W2*k, 0); fill_ridge(c, pts, H); c.restore()
        items = [(r.uniform(0, W2), r.uniform(.7, 1.25)*th, r.randrange(999)) for _ in range(trees)]; win = []
        for x, hh, sd in items:
            for k in (0, 1): pine(c, x+W2*k, f(x)+8, hh, sd)
        for x, ww, hh, sd in huts:
            for k in (0, 1): hut(c, x+W2*k, f(x+ww/2)+4, ww, hh, sd)
            win.append((x+ww*.24, f(x+ww/2)+4-hh*.66, ww*.17, hh*.34)); win.append((x+ww*.6, f(x+ww/2)+4-hh*.66, ww*.17, hh*.34))
        return paper(arr(s), top, bot, rim=rim, rim_a=ra, light=(0, -1), shadow=(0, -8, 16, .4), y0=base-amp-60, y1=base+190), win
    L['h1'], _ = far(31, 716, 34, '#27377f', '#1a2660', 16, 62)
    L['h2'], L['w2'] = far(47, 778, 26, '#18235a', '#101a45', 12, 104, huts=[(180, 92, 52, 1), (300, 74, 44, 2), (860, 96, 54, 3), (1130, 80, 46, 4)], rim='#7f92d8', ra=.36)
    # raasta
    s, c = canvas(W2+W, H); pts, f = ridge(W2, H, GY, 9, 77, n=40); L['f'] = f
    for k in (0, 1): c.save(); c.translate(W2*k, 0); fill_ridge(c, pts, H); grass(c, 0, W2, lambda x: f(x), 5, 6, 22, 7); c.restore()
    for x, hh, sd in ((520, 330, 5), (1210, 300, 9)):
        for k in (0, 1): bare_tree(c, x+W2*k, f(x)+6, hh*.27, -math.pi/2+.07, 15, sd)
    for x in (110,):
        for k in (0, 1):
            X = x+W2*k; y = f(x)+6; c.arc(X, y-54, 21, math.pi, 2*math.pi); c.line_to(X+21, y+6); c.line_to(X-21, y+6); c.close_path(); c.fill()
    L['g'] = paper(arr(s), '#0a1030', '#05081c', rim='#93a4e4', rim_a=.42, light=(0, -1), shadow=(0, -8, 18, .45), y0=GY-60, y1=H, tex=3.5)
    # sabse aage dhundhla
    s, c = canvas(W2+W, H)
    for k in (0, 1): c.save(); c.translate(W2*k, 0); grass(c, 0, W2, lambda x: 1262+10*math.sin(x/90), 15, 70, 170, 17); bare_tree(c, 640, 1330, 190, -1.5, 26, 21); c.restore()
    L['fg'] = cv2.GaussianBlur(paper(arr(s), '#04061a', '#02030d', shadow=None, tex=1), (0, 0), 4.2)
    L['fog'] = fog_tex()
    return L
def _raasta_frame(L, t, who="dakiya"):
    v = 96; X = 60+v*t; W2 = 1440; img = L['sky'].copy()
    over(img, L['c1'], 380-13*t, 300); over(img, L['c2'], -70+9*t, 560)
    over(img, L['h1'][:, int(X*.16):int(X*.16)+W])
    x2 = X*.34; over(img, L['h2'][:, int(x2):int(x2)+W]); n = len(L['w2'])
    for i, (wx, wy, ww, wh) in enumerate(L['w2']):
        for k in (0, 1):
            sx = wx+W2*k-x2; off = .55+.62*(i//2 % 2)+(i % 2)*.28+(i//2)*.33
            if -40 < sx < W+40 and t < off: cv2.rectangle(img, (int(sx), int(wy)), (int(sx+ww), int(wy+wh)), bgr('#ffb648'), -1); light(img, sx+ww/2, wy+wh/2, 52, '#8a4a10', .95)
    fog(img, L['fog'], 40+t*22, 660, '#5b6fba', .26)
    over(img, L['g'][:, int(X):int(X)+W])
    # dakiya
    px, py = 300, GY-150; ph = t*2*math.pi/1.12; gy = L['f']((X+px) % W2); bw, bh = 400, 420
    s, c = canvas(bw, bh); c.translate(150, 214); hx, hy = KIRDAAR[who](c, ph, t); m = arr(s)
    ox, oy = px-150, gy-168-214+3
    sway = math.sin(t*3.1)*.13; lx, ly = ox+150+hx, oy+214+hy; fl = .86+.1*math.sin(t*17)+.07*math.sin(t*29+1)
    gx, gyy = lx+math.sin(-sway)*44, ly+44
    light(img, gx, gyy, 260, '#94430c', .7*fl, 1.8)
    e_c = cv2.subtract(m, shift(m, 1.6, 2.2)); e_w = cv2.subtract(m, shift(m, -2.8, -.4))
    yy, xx = np.mgrid[0:bh, 0:bw].astype(np.float32); d = np.sqrt((xx+ox-gx)**2+(yy+oy-gyy)**2); fall = np.clip(1-d/235, 0, 1)**1.1
    a = m.astype(np.float32)/255; col = np.zeros((bh, bw, 3), np.float32)+np.float32(bgr('#060919'))+fall[..., None]*np.float32(bgr('#3a1d08'))*.9
    col += (np.float32(bgr('#dfe5ff'))-col)*(cv2.GaussianBlur(e_c, (0, 0), .7).astype(np.float32)/255*.62)[..., None]
    col += (np.float32(bgr('#ffb04a'))-col)*(cv2.GaussianBlur(e_w, (0, 0), .8).astype(np.float32)/255*fall*1.25).clip(0, 1)[..., None]
    over(img, np.dstack([np.clip(col*a[..., None], 0, 255), a*255]).astype(np.uint8), ox, oy)
    if who == 'dakiya':
        def rq(pts, colr): cv2.fillPoly(img, [np.int32([(p[0]*8, p[1]*8) for p in pts])], bgr(colr), cv2.LINE_AA, 3)
        bx, by = ox+150-30, oy+214-22-abs(math.sin(ph))*5
        rq([(bx-14, by-20), (bx+4, by-34), (bx+10, by-20), (bx-2, by-14)], '#e9dcb4'); rq([(bx+4, by-20), (bx+16, by-31), (bx+22, by-18)], '#cbbb8e')
    if who == 'aurat': light(img, ox+150+17, oy+214-146, 15, '#ff3a1c', .9*fl, 1.4)
    # laalten
    s, c = canvas(110, 120); c.translate(55, 12); c.rotate(sway); lantern(c, 0, 0, 1., 'glass'); g = arr(s)
    s, c = canvas(110, 120); c.translate(55, 12); c.rotate(sway); lantern(c, 0, 0, 1., 'frame'); fm = arr(s)
    over(img, paper(g, '#fff0b8', '#ffab2e', shadow=None, tex=0), lx-55, ly-12); over(img, paper(fm, '#0a0a14', '#0a0a14', rim='#ffc56a', rim_a=.6, light=(1, 0), shadow=None, tex=0), lx-55, ly-12)
    light(img, gx, gyy, 78, '#ff9a2a', .75*fl, 1.6)
    # zameen par roshni
    pool = np.zeros((90, 460, 3), np.uint8); light(pool, 230, 45, 45, '#7a4312', .8*fl, 1.2); pool = cv2.resize(pool[:, 185:276], (430, 70)); y0 = int(gy)-14; x0 = int(gx-215)
    xs = max(0, x0); xe = min(W, x0+430); img[y0:y0+70, xs:xe] = cv2.add(img[y0:y0+70, xs:xe], pool[:, xs-x0:xe-x0])
    fog(img, L['fog'], 700+t*60, 820, '#4c60ae', .3)
    over(img, L['fg'][:, int((X-60)*2.7+20) % W2:int((X-60)*2.7+20) % W2+W])
    return img
def _dar_build():
    L={}
    s,c=canvas(W,H); c.rectangle(0,0,W,H); c.fill(); wall=paper(arr(s),'#131a40','#0c1130',shadow=None,tex=7,y0=0,y1=FY)[...,:3].copy()
    # eent ki halki rekhaayein
    s,c=canvas(W,H); c.set_line_width(2)
    for i in range(20):
        y=20+i*44; c.move_to(0,y); c.line_to(W,y); c.stroke()
        for k in range(8): x=k*104+(i%2)*52; c.move_to(x,y); c.line_to(x,y+44); c.stroke()
    m=arr(s).astype(np.float32)/255*.3; wall=(wall*(1-m[...,None])).astype(np.uint8)
    s,c=canvas(W,H); c.rectangle(0,FY,W,H-FY); c.fill(); wall=over(wall,paper(arr(s),'#1a1d44','#0a0c20',rim='#5a68b0',rim_a=.4,shadow=(0,-10,18,.6),tex=6,y0=FY,y1=H)); L['wall']=wall
    def lay(fn,a,b,rim='#ffc46a',ra=.5,lt=(0,1),sh=(0,6,14,.6),y0=60,y1=FY,tex=6):
        s,c=canvas(W,H); fn(c); return paper(arr(s),a,b,rim=rim,rim_a=ra,light=lt,shadow=sh,y0=y0,y1=y1,tex=tex)
    L['frame']=lay(lambda c:(c.rectangle(112,96,496,FY-96),c.fill()),'#2c1a16','#4a2a18',ra=.3)
    s,c=canvas(W,H); c.rectangle(150,140,420,FY-140); c.fill(); L['glow']=paper(arr(s),'#ffb64a','#ffe9ad',shadow=None,tex=0,y0=140,y1=FY)
    def leaf(x):
        def f(c): c.rectangle(x,140,207,FY-140-20); c.fill()
        base=lay(f,'#35201a','#57331d',rim='#ffcf7a',ra=.75,sh=(0,0,8,.5))
        for i,(y,h) in enumerate(((168,170),(362,190),(576,216))):
            ins=lay(lambda c:(c.rectangle(x+26,y,155,h),c.fill()),'#22130f','#3b2115',rim='#000000',ra=.7,lt=(0,-1),sh=None); base=over4(base,ins)
            up=lay(lambda c:(poly(c,[(x+103,y+16),(x+165,y+h/2),(x+103,y+h-16),(x+41,y+h/2)]),c.fill()),'#4a2b1b','#6b4022',rim='#ffc46a',ra=.55,sh=(0,4,6,.6)); base=over4(base,up)
        for y in (190,560,770):
            for dx in (14,193): base=over4(base,lay(lambda c:(c.arc(x+dx,y,5,0,7),c.fill()),'#1a1012','#1a1012',rim='#ffcf7a',ra=.8,lt=(0,1),sh=None))
        return base
    L['l1'],L['l2']=leaf(150),leaf(363)
    # ghode ki naal
    s,c=canvas(W,H); c.set_line_width(13); c.arc(360,86,27,math.pi*.86,math.pi*2.14); c.stroke(); L['naal']=paper(arr(s),'#4a4660','#2a2742',rim='#aeb8ee',rim_a=.6,light=(-.4,-1),shadow=(0,5,6,.6),y0=50,y1=120)
    return L
def envelope(t,scale,sq,rot):
    w,h=int(250*scale),int(160*scale*sq); s,c=canvas(420,320); c.translate(210,160); c.rotate(rot); c.rectangle(-w/2,-h/2,w,h); c.fill(); m=arr(s)
    e=paper(m,'#fff0cb','#dcc593',rim='#ffffff',rim_a=.6,light=(0,-1),shadow=(0,9,9,.75),tex=4,y0=110,y1=220)
    s,c=canvas(420,320); c.translate(210,160); c.rotate(rot); c.set_line_width(2.4); c.move_to(-w/2,-h/2); c.line_to(0,h*.12); c.line_to(w/2,-h/2); c.stroke(); g=arr(s); e=over4(e,np.dstack([np.zeros((320,420,3),np.uint8),(g*.4).astype(np.uint8)]))
    s,c=canvas(420,320); c.translate(210,160); c.rotate(rot); c.save(); c.translate(0,h*.1); c.scale(1,sq); c.arc(0,0,17*scale,0,7); c.restore(); c.fill(); return over4(e,paper(arr(s),'#d32a1c','#8f150c',rim='#ff9a80',rim_a=.6,light=(-.4,-1),shadow=(0,2,3,.5),tex=0,y0=140,y1=180))
def _dar_frame(L, t, cheez="chitthi", pair=True):
    img=L['wall'].copy(); knock=0.
    for k in (.28,.5,.72): q=t-k; knock+= math.exp(-q*16)*math.sin(q*70)*5 if q>0 else 0
    fl=.88+.07*math.sin(t*13)+.05*math.sin(t*31+1)
    over(img,L['frame']); over(img,L['naal']); over(img,cv2.convertScaleAbs(L['glow'],alpha=1) if fl>=1 else L['glow'])
    over(img,L['l1'],-knock*.4,0); over(img,L['l2'],knock*.5,0)
    # zanjeer
    sag=26+abs(knock)*2; pts=[(306+108*u,430+sag*4*u*(1-u)+(6*math.sin(t*9)*math.exp(-t*.9)*math.sin(u*3.14))) for u in [i/11 for i in range(12)]]; s,c=canvas(W,H); c.set_line_width(4.6)
    for i,(x,y) in enumerate(pts): c.save(); c.translate(x,y); c.rotate(.5 if i%2 else -.5); c.scale(1,.62 if i%2 else .95); c.new_sub_path(); c.arc(0,0,8,0,7); c.restore(); c.stroke()
    c.arc(300,424,9,0,7); c.fill(); c.arc(420,424,9,0,7); c.fill(); over(img,paper(arr(s),'#5d5a72','#3c394f',rim='#ffd28a',rim_a=.75,light=(0,1),shadow=(0,6,5,.7),tex=2,y0=410,y1=480))
    light(img,360,FY,330,'#8a4210',.5*fl,1.7)
    # neeche ki daraar aur pairon ki parchhai
    fs=(smooth((t-.1)/.5)*(1-smooth((t-2.75)/.4)) if pair else 0.); d=6*math.sin(t*1.7)
    y0=FY-20; bar=img[y0:FY,150:570].astype(np.float32); warm=np.zeros_like(bar)+np.float32(bgr('#ffe3a0'))*fl; a=np.ones((20,420),np.float32)
    for cx in (302+d,392+d): x=np.abs(np.arange(420)-(cx-150)); a*=1-fs*np.clip((27-x)/7,0,1)[None,:]*.96
    img[y0:FY,150:570]=np.clip(warm*a[...,None]+np.float32(bgr('#120a08'))*(1-a[...,None]),0,255).astype(np.uint8)
    hh=H-FY; yy=np.arange(hh,dtype=np.float32)[:,None]/hh; xx=np.arange(W,dtype=np.float32)[None,:]; c0=360; hw=210+yy*330; u=(xx-c0)/hw; e=np.clip((1-np.abs(u))*7,0,1)*np.clip(1.15-yy*1.35,0,1)**1.4
    for cx in (302+d,392+d): uc=(cx-c0)/210; e*=1-fs*np.clip((.125+.02*yy-np.abs(u-uc))*14,0,1)*.9
    fl0=img[FY:].astype(np.float32); img[FY:]=np.clip(fl0+np.float32(bgr('#c8741c'))*e[...,None]*.95*fl,0,255).astype(np.uint8)
    q=ease_out((t-1.0)/.95)
    if t>1.0 and cheez=='haath': _ungliyan(img, t, q, fl)
    if t>1.0 and cheez=='chitthi':
        y=lerp(FY-14,FY+92,q); sc=lerp(.62,1.02,q); env=envelope(t,sc,.52,lerp(-.03,.13,q)); 
        if y-60<FY: env=env.copy(); cut=int(FY-(y-160)); env[:max(0,cut)]=0
        over(img,env,360-210+lerp(0,16,q),y-160)
    z=1+.05*t/3.3; return cv2.warpAffine(img,np.float32([[z,0,360*(1-z)],[0,z,860*(1-z)]]),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
def _chi_build(likha=('सेवा में', 'मोहन', 'पता  जहाँ तुम अभी हो'), mohar=('मृत पत्र', 'विभाग'), ticket='प्रेत डाक'):
    L={}; s,c=canvas(W,H); c.rectangle(0,0,W,H); c.fill(); fl=paper(arr(s),'#2a1c1c','#1c1218',shadow=None,tex=7)[...,:3].copy()
    r=random.Random(4); s,c=canvas(W,H)
    for x in (0,150,296,452,600,720): c.set_line_width(5); c.move_to(x,0); c.line_to(x,H); c.stroke()
    for x,y in ((75,250),(222,900),(374,90),(526,1010),(660,420)): c.set_line_width(4); c.move_to(x-74,y); c.line_to(x+74,y); c.stroke()
    fl=(fl*(1-arr(s).astype(np.float32)[...,None]/255*.75)).astype(np.uint8); s,c=canvas(W,H); c.set_line_width(1.4)
    for _ in range(120): x,y=r.uniform(0,W),r.uniform(0,H); l=r.uniform(40,190); c.move_to(x,y); c.curve_to(x+r.uniform(-5,5),y+l*.3,x+r.uniform(-5,5),y+l*.7,x,y+l); c.stroke()
    L['floor']=(fl*(1-arr(s).astype(np.float32)[...,None]/255*.28)).astype(np.uint8)
    P=60; w,h=EW+2*P,EH+2*P; s,c=canvas(w,h); r=random.Random(7); pts=[]
    for i in range(24): pts.append((P+EW*i/24,P+r.uniform(-1.6,1.6)))
    for i in range(16): pts.append((P+EW+r.uniform(-1.6,1.6),P+EH*i/16))
    for i in range(24): pts.append((P+EW-EW*i/24,P+EH+r.uniform(-1.6,1.6)))
    for i in range(16): pts.append((P+r.uniform(-1.6,1.6),P+EH-EH*i/16))
    poly(c,pts); c.fill(); e=paper(arr(s),'#f7e8c3','#dcc391',rim='#ffffff',rim_a=.5,light=(-.6,-.6),shadow=(10,14,16,.7),tex=8,y0=P,y1=P+EH)
    # purane daag
    st=cv2.GaussianBlur(np.random.default_rng(3).normal(0,1,(h,w)).astype(np.float32),(0,0),34); st=np.clip(st/st.std()-.5,0,2)*.07; e[...,:3]=(e[...,:3]*(1-st[...,None]*np.float32([1.5,1.05,.7]))).clip(0,255).astype(np.uint8)
    # daak ticket: perforated
    tx,ty,tw,th=P+EW-142,P+26,112,136; s,c=canvas(w,h); c.rectangle(tx,ty,tw,th); c.fill(); m=arr(s); s,c=canvas(w,h)
    for i in range(12): [(c.arc(x,y,4.6,0,7),c.fill()) for x,y in ((tx+tw*i/11,ty),(tx+tw*i/11,ty+th))]
    for i in range(14): [(c.arc(x,y,4.6,0,7),c.fill()) for x,y in ((tx,ty+th*i/13),(tx+tw,ty+th*i/13))]
    m=cv2.subtract(m,arr(s)); e=over4(e,paper(m,'#fffaf0','#efe2c6',shadow=(2,3,3,.45),tex=3,y0=ty,y1=ty+th))
    s,c=canvas(w,h); c.rectangle(tx+11,ty+11,tw-22,th-22); c.fill(); e=over4(e,paper(arr(s),'#a3221a','#6f120e',shadow=None,tex=4,y0=ty,y1=ty+th))
    ox,oy=tx+tw/2,ty+58; s,c=canvas(w,h); blob(c,[(ox-23,oy-20),(ox-16,oy-34),(ox-7,oy-25),(ox+7,oy-25),(ox+16,oy-34),(ox+23,oy-20),(ox+22,oy+14),(ox,oy+32),(ox-22,oy+14)],.42); c.fill(); e=over4(e,paper(arr(s),'#1b0d14','#1b0d14',shadow=None,tex=0))
    s,c=canvas(w,h); [(c.arc(ox+k*9.5,oy-10,8,0,7),c.fill()) for k in (-1,1)]; e=over4(e,paper(arr(s),'#ffd23f','#ffb52a',shadow=None,tex=0,y0=oy-20,y1=oy)); s,c=canvas(w,h); [(c.arc(ox+k*9.5,oy-10,3,0,7),c.fill()) for k in (-1,1)]; poly(c,[(ox-4,oy-1),(ox+4,oy-1),(ox,oy+7)]); c.fill(); e=over4(e,paper(arr(s),'#0a0406',shadow=None,tex=0))
    t=cap.mask(ticket,25,0,None,8)[0]; put(e,t,ox-t.shape[1]/2,ty+th-48,'#ffe9bf')
    # mohar
    s,c=canvas(w,h); mx,my=P+352,P+92; c.set_line_width(3.4); c.arc(mx,my,58,0,7); c.stroke(); c.set_line_width(1.8); c.arc(mx,my,49,0,7); c.stroke(); c.set_line_width(3)
    for i in range(5): y=my-32+i*16; c.move_to(mx+66,y); [c.curve_to(mx+80+j*30,y-9,mx+82+j*30,y+9,mx+96+j*30,y) for j in range(4)]; c.stroke()
    g=np.random.default_rng(5).random((h,w)).astype(np.float32); mk=(arr(s)*np.clip(cv2.GaussianBlur(g,(0,0),1.3)*3.4-.9,.25,1)).astype(np.uint8); put(e,mk,0,0,'#3a2450',.72)
    for s_,dy,z in zip(mohar,(-46,-14),(29,29)): t=cap.mask(s_,z,0,None,8)[0]; put(e,t,mx-t.shape[1]/2,my+dy,'#3a2450',.8)
    L['env']=e; L['P']=P; L['lines']=[(lines_mask(s_,z),P+x,P+y) for s_,z,x,y in zip(likha,(36,66,44),(44,72,72),(150,186,292))]
    # lambi ungliyon wala haath
    s,c=canvas(W,H); c.translate(395,-40)
    for x0,x1,y1,w0 in ((-86,-128,470,17),(-40,-52,560,18),(12,22,580,18),(62,92,520,17)):
        limb(c,(x0,150),((x0+x1)/2-6,(150+y1)/2),w0+3,w0-3); limb(c,((x0+x1)/2-6,(150+y1)/2),(x1,y1-40),w0-3,w0-9); poly(c,[(x1-9,y1-44),(x1+9,y1-44),(x1+2,y1+18)]); c.fill()
    limb(c,(-104,120),(-196,300),19,13); limb(c,(-196,300),(-214,372),13,7); blob(c,[(-104,-60),(80,-60),(92,140),(60,190),(-60,196),(-112,150)]); c.fill(); L['hand']=cv2.GaussianBlur(arr(s),(0,0),7)
    return L
def _chi_frame(L, t, haath=True):
    img=L['floor'].copy(); fl=.85+.09*math.sin(t*11)+.06*math.sin(t*27+2); light(img,60,260,760,'#a35412',.62*fl,1.5)
    e=L['env'].copy()
    for (m,x,y),a,d in zip(L['lines'],(-1,.25,.95),(.1,.65,1.15)):
        q=min(1,max(0,(t-a)/d)); 
        if q>0: mm=m.copy(); w=m.shape[1]; ramp=np.clip((q*(w+30)-np.arange(w))/18,0,1); put(e,(mm*ramp[None,:]).astype(np.uint8),x,y,'#2a1420',.92)
    h,w=e.shape[:2]; z=1.02+.045*t/3.4; a=-.085+.01*t; M=[[z*math.cos(a),-z*math.sin(a),0],[z*math.sin(a),z*math.cos(a),0]]; M[0][2]=360-(M[0][0]*w/2+M[0][1]*h/2); M[1][2]=560-(M[1][0]*w/2+M[1][1]*h/2)
    over(img,moved(e,M,(W,H))); light(img,60,260,820,'#7a3a0c',.3*fl,1.6)
    q=smooth((t-2.0)/1.0); 
    if q>0 and haath: m=cv2.warpAffine(L['hand'],np.float32([[1,0,10*math.sin(t*3)],[0,1,lerp(-640,0,q)]]),(W,H)); img=cv2.multiply(img,cv2.merge([255-cv2.convertScaleAbs(m,alpha=.74)]*3),scale=1/255.)
    return img
def _khi_build():
    L={}; img=np.zeros((H,W,3),np.uint8); img[:]=bgr('#0d1335')
    for i,(R,a,b) in enumerate([(620,'#101a45','#16225a'),(470,'#1a2862','#243577'),(330,'#2a3d84','#3a529c')]):
        s,c=canvas(W,H); r=random.Random(i+3); blob(c,[(470+math.cos(k/30*6.283)*R*(1+r.uniform(-.02,.02)),300+math.sin(k/30*6.283)*R*(1+r.uniform(-.02,.02))) for k in range(30)]); c.fill(); m=arr(s); img=over(img,paper(m,a,b,rim='#9fb2ee',rim_a=.3,light=(.3,.9),tex=3,shadow=None))
        sh=cv2.GaussianBlur(255-m,(0,0),14).astype(np.float32)/255*(m.astype(np.float32)/255)*.5; img=(img.astype(np.float32)*(1-sh[...,None])).astype(np.uint8)
    s,c=canvas(W,H); c.arc(486,296,92,0,7); c.fill(); over(img,paper(arr(s),'#fdf0cc','#e9c98c',tex=4,shadow=(0,4,16,.3),y0=200,y1=390)); light(img,486,296,260,'#5a5488',.6)
    s,c=canvas(W,H); bare_tree(c,650,900,150,-1.75,20,4); over(img,paper(arr(s),'#0c1233','#080c22',rim='#8fa2e6',rim_a=.4)); L['out']=img
    s,c=canvas(W,H); c.rectangle(0,0,W,H); c.fill(); m=arr(s); m[Y0:Y1,X0:X1]=0; L['wall']=paper(m,'#171b3e','#0a0d22',rim='#8fa2e6',rim_a=.35,light=(0,1),shadow=(0,0,26,.7),tex=7)
    def lay(fn,a,b,rim='#93a6ea',ra=.5,lt=(.5,-.6),sh=(0,8,12,.6),tex=5): s,c=canvas(W,H); fn(c); return paper(arr(s),a,b,rim=rim,rim_a=ra,light=lt,shadow=sh,y0=Y0-40,y1=Y1+40,tex=tex)
    def fr(c):
        c.set_line_width(34); c.set_line_join(cairo.LINE_JOIN_MITER); c.rectangle(X0-6,Y0-6,X1-X0+12,Y1-Y0+12); c.stroke(); c.rectangle(X0-46,Y1+8,X1-X0+92,34); c.fill()
    L['frame']=lay(fr,'#3a241c','#24140f')
    def bars(c):
        for i in range(1,6): x=X0+(X1-X0)*i/6; c.rectangle(x-6,Y0,12,Y1-Y0); c.fill()
        for y in (Y0+190,Y0+470): c.rectangle(X0,y-6,X1-X0,12); c.fill()
    L['bars']=lay(bars,'#20223c','#12142a',sh=(0,4,7,.55))
    def parda(sx):
        def f(c):
            x=X0-70 if sx>0 else X1+70; c.move_to(x-sx*70,Y0-70); c.line_to(x+sx*128,Y0-70); c.curve_to(x+sx*120,Y0+250,x+sx*70,Y0+330,x+sx*34,Y0+430); c.curve_to(x+sx*52,Y0+560,x+sx*66,Y1+20,x+sx*50,Y1+120); c.line_to(x-sx*80,Y1+120); c.close_path(); c.fill()
        a=lay(f,'#6f1820','#3a0b14',rim='#ff9a7a',ra=.35,sh=(0,6,18,.7)); s,c=canvas(W,H); c.set_line_width(5)
        for k in range(4): x=(X0-120 if sx>0 else X1+120)+sx*k*44; c.move_to(x,Y0-66); c.curve_to(x+sx*8,Y0+240,x-sx*(k*13),Y0+330,x-sx*(k*22),Y0+440); c.curve_to(x-sx*(k*14),Y0+600,x-sx*k*6,Y1,x-sx*k*10,Y1+118); c.stroke()
        g=cv2.min(cv2.GaussianBlur(arr(s),(0,0),2.4),a[...,3]); return over4(a,np.dstack([np.zeros((H,W,3),np.uint8),(g*.45).astype(np.uint8)]))
    L['p1'],L['p2']=parda(1),parda(-1); return L
def _bust(c):
    """saamne se: kandhe, gardan, lamba chehra, topi"""
    blob(c,[(-190,330),(-178,232),(-120,190),(-46,170),(46,170),(120,190),(178,232),(190,330)],.4); c.fill(); c.rectangle(-190,320,380,300); c.fill(); poly(c,[(-34,90),(34,90),(48,190),(-48,190)]); c.fill()
    blob(c,[(-72,-60),(-78,-10),(-66,50),(-40,104),(-14,128),(14,128),(40,104),(66,50),(78,-10),(72,-60)],.45); c.fill()
    for k in (-1,1): blob(c,[(k*74,-22),(k*92,-34),(k*96,0),(k*82,34),(k*70,26)]); c.fill()
def _topi(c):
    c.move_to(-88,-62); c.curve_to(-106,-120,-96,-168,-40,-172); c.curve_to(0,-186,50,-182,60,-168); c.curve_to(104,-158,104,-112,88,-62); c.close_path(); c.fill(); c.move_to(-94,-66); c.curve_to(-60,-84,60,-84,94,-66); c.curve_to(82,-38,48,-28,0,-28); c.curve_to(-48,-28,-82,-38,-94,-66); c.close_path(); c.fill()
def _khi_frame(L, t, who="dakiya", fade=True):
    img=L['out'].copy(); rise=ease_out((t-.05)/.8); y=lerp(1010,520,rise); a=lerp(0,.23,smooth((t-1.75)/.75)); fl=.86+.09*math.sin(t*17)+.05*math.sin(t*31); lx,ly=478,lerp(1100,712,ease_out((t-.35)/.9))
    light(img,lx,ly,420,'#9a4a10',.75*fl,1.7)
    def sh(fn,b,c_): s,c=canvas(W,H); c.translate(352,y); c.save(); fn(c); c.restore(); return arr(s)
    s,c=canvas(W,H); c.translate(352,y); c.save(); c.translate(0,140); c.rotate(a); c.translate(0,-140); (_bust(c), who == "aurat" and _baal(c)); c.restore(); m=arr(s)
    yy,xx=np.mgrid[0:H,0:W].astype(np.float32); fall=np.clip(1-np.sqrt((xx-lx)**2+(yy-ly)**2)/430,0,1)**1.2
    ew=cv2.GaussianBlur(cv2.subtract(m,shift(m,-4,-3.)),(0,0),1.1).astype(np.float32)/255; ec=cv2.GaussianBlur(cv2.subtract(m,shift(m,2.4,2.4)),(0,0),.8).astype(np.float32)/255
    col=np.zeros((H,W,3),np.float32)+np.float32(bgr('#0a0b1c'))+fall[...,None]*np.float32(bgr('#5a2a0c'))*.95; col+=(np.float32(bgr('#b9c6ff'))-col)*(ec*.4)[...,None]; col+=(np.float32(bgr('#ffb04a'))-col)*(ew*fall*1.5).clip(0,1)[...,None]
    k=m.astype(np.float32)/255; over(img,np.dstack([np.clip(col*k[...,None],0,255),k*255]).astype(np.uint8))
    if who == 'dakiya':
        s,c=canvas(W,H); c.translate(352,y); c.translate(0,140); c.rotate(a); c.translate(0,-140); _topi(c); over(img,paper(arr(s),'#141735','#0a0c20',rim='#b9c6ff',rim_a=.6,light=(.4,-.8),shadow=(0,8,9,.8),tex=3,y0=y-190,y1=y))
        s,c=canvas(W,H); c.translate(352,y); c.translate(0,140); c.rotate(a); c.translate(0,-140); c.arc(0,-118,15,0,7); c.fill(); over(img,paper(arr(s),'#e9b84a','#9a6a1c',rim='#fff3c0',rim_a=.7,light=(-.3,-1),shadow=(0,2,3,.6),tex=0,y0=y-134,y1=y-100))
    if who == 'aurat': s,c=canvas(W,H); c.translate(352,y+140); c.rotate(a); c.translate(0,-140); c.arc(0,-34,9,0,7); c.fill(); over(img,paper(arr(s),'#e23420','#a31a10',shadow=None,tex=0))
    # aankhein
    op=smooth((t-1.05)/.16)*(1-max(0,1-abs(t-1.62)/.07))
    if op>.02:
        ca,sa=math.cos(a),math.sin(a)
        for kx in (-1,1):
            px,py=kx*31,8-140; ex,ey=352+px*ca-py*sa,y+140+px*sa+py*ca; light(img,ex,ey,95,'#ffd21f',.7*op,2.); cv2.ellipse(img,(int(ex*8),int(ey*8)),(int(17*8),int(max(.8,14*op)*8)),math.degrees(a),0,360,bgr('#fff04a'),-1,cv2.LINE_AA,3); cv2.ellipse(img,(int((ex+2)*8),int(ey*8)),(int(4*8),int(max(.6,6*op)*8)),math.degrees(a),0,360,bgr('#1a0f00'),-1,cv2.LINE_AA,3); light(img,ex,ey,22,'#fff6a0',.5*op,1.2)
    # muskaan
    sm=smooth((t-2.2)/.5)
    if sm>.02:
        s,c=canvas(W,H); c.translate(352,y); c.translate(0,140); c.rotate(a); c.translate(0,-140); c.move_to(-36*sm,74); c.curve_to(-18*sm,98,18*sm,98,36*sm,74); c.curve_to(18*sm,86,-18*sm,86,-36*sm,74); c.fill(); over(img,paper(arr(s),'#ffc04a','#ff8a1e',shadow=None,tex=0,y0=y+70,y1=y+98))
    over(img,L['bars'])
    # salaakh pakadti ungliyan
    q=ease_out((t-.85)/.4)
    if q>0:
        bx=X0+(X1-X0)*2/6; s,c=canvas(W,H); 
        for i in range(4): yy_=y+168+i*27+lerp(60,0,q); limb(c,(bx-34*q,yy_+5),(bx+5,yy_-2),9,8); limb(c,(bx+5,yy_-2),(bx+17,yy_+13),8,4)
        over(img,paper(arr(s),'#2b2036','#171226',rim='#ffb04a',rim_a=.7*fl,light=(.8,.3),shadow=(0,5,6,.7),tex=2))
    # laalten
    s,c=canvas(130,150); c.translate(65,12); c.rotate(.06*math.sin(t*3)); lantern(c,0,0,1.45,'glass'); g=arr(s); s,c=canvas(130,150); c.translate(65,12); c.rotate(.06*math.sin(t*3)); lantern(c,0,0,1.45,'frame'); f=arr(s)
    over(img,paper(g,'#fff0b8','#ffab2e',shadow=None,tex=0),lx-65,ly-70); over(img,paper(f,'#0a0a14',rim='#ffc56a',rim_a=.6,light=(1,0),shadow=None,tex=0),lx-65,ly-70); light(img,lx,ly-10,110,'#ff9a2a',.8*fl,1.6)
    over(img,L['wall']); over(img,L['frame']); d=4*math.sin(t*1.3); over(img,L['p1'],d-4,0); over(img,L['p2'],4-d,0)
    z=1+.1*smooth(t/3.4); img=cv2.warpAffine(img,np.float32([[z,0,356*(1-z)],[0,z,480*(1-z)]]),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); return img

def _ungliyan(img, t, q, fl):
    """darwaaze ke neeche se aata lambi ungliyon wala haath"""
    s, c = canvas(W, H); tap = lambda i: max(0, math.sin(t*6.4-i*.75))**6*7*q; base = FY-16+16*q
    c.move_to(262, FY-14); c.curve_to(268, base+8, 300, base+16, 340, base+15); c.curve_to(372, base+14, 392, base+4, 396, FY-14); c.close_path(); c.fill()
    for i, (x, L_, lean, w) in enumerate(((278, 92, -22, 9.5), (311, 118, -8, 10.5), (343, 121, 7, 10.5), (374, 98, 21, 9.5))):
        L_ *= q; a = (x, base+4); k1 = (x+lean*.35, base+L_*.42); k2 = (x+lean*.78, base+L_*.76-tap(i)); e = (x+lean*1.05, base+L_-tap(i)*1.6)
        limb(c, a, k1, w, w*.92); limb(c, k1, k2, w*1.02, w*.74); limb(c, k2, e, w*.78, w*.5); n = math.atan2(e[1]-k2[1], e[0]-k2[0]); u, v = math.cos(n), math.sin(n); r = w*.5; c.move_to(e[0]-v*r, e[1]+u*r); c.curve_to(e[0]-v*r+u*12*q, e[1]+u*r+v*12*q, e[0]+u*20*q, e[1]+v*20*q, e[0]+u*25*q, e[1]+v*25*q); c.curve_to(e[0]+v*r*.6+u*13*q, e[1]-u*r*.6+v*13*q, e[0]+v*r+u*7*q, e[1]-u*r+v*7*q, e[0]+v*r, e[1]-u*r); c.close_path(); c.fill()
    m = arr(s); m[:FY-1] = 0; over(img, paper(m, '#2c1d26', '#150d18', rim='#ffd08a', rim_a=.9*fl, light=(0, -1), shadow=(0, 15, 8, .7), tex=5, y0=FY, y1=FY+120))
def _baal(c):
    for k in (-1, 1): c.move_to(0, -92); c.curve_to(k*70, -104, k*112, -60, k*106, 20); c.curve_to(k*104, 110, k*128, 190, k*104, 300); c.curve_to(k*84, 260, k*74, 200, k*66, 120); c.curve_to(k*66, 60, k*74, 0, k*44, -44); c.curve_to(k*30, -62, k*10, -66, 0, -64); c.close_path(); c.fill()
def aurat(c, ph, t):
    """ghunghat wali aurat: chalti nahi, tairti hai. Pair ulte hain."""
    w = lambda k, a=1.: math.sin(t*2.6+k)*a; c.save(); c.translate(0, -3+w(0, 2.5))
    for x in (4, -22): blob(c, [(x+9, 160), (x-2, 158), (x-18, 164), (x-29, 169), (x-20, 172), (x+8, 172)], .5); c.fill()
    c.move_to(15, -116); c.curve_to(30, -92, 26, -62, 21, -30); c.curve_to(22, 30, 34, 90, 44+w(1, 3), 164)
    for i in range(1, 8): x = 44-19.5*i; c.curve_to(x+13, 158+w(i*.9, 4), x+6, 172+w(i*.9+1, 4), x, 164+(i % 2)*6+w(i*.7, 3))
    c.curve_to(-58+w(5, 6), 90, -36, 20, -30, -30); c.curve_to(-42, -70, -34, -108, -12, -124); c.close_path(); c.fill()
    c.move_to(-24, -128); c.curve_to(-34, -158, -14, -182, 8, -180); c.curve_to(30, -178, 38, -156, 36, -134); c.curve_to(35, -118, 30, -110, 25, -100); c.curve_to(12, -112, -6, -112, -20, -104); c.close_path(); c.fill()
    c.move_to(-20, -150); c.curve_to(-44+w(2, 5), -130, -50+w(3, 8), -70, -70+w(4, 12), -14); c.curve_to(-58+w(4, 10), -20, -40, -40, -24, -60); c.close_path(); c.fill()
    hand = (72, -88+w(6, 2)); el = ik(8, -100, *hand, 42, 44, -1); limb(c, (8, -100), el, 9, 6); limb(c, el, hand, 6, 3.2); c.restore(); return hand[0], hand[1]+1
def buzurg(c, ph, t):
    """jhuka hua buzurg, lathi ke saath"""
    bob = -abs(math.sin(ph))*3
    def foot(p): p %= 2*math.pi; u = p/math.pi if p < math.pi else (p-math.pi)/math.pi; return (26-52*u, 168) if p < math.pi else (-26+52*smooth(u), 168-13*math.sin(u*math.pi))
    for off in (math.pi, 0): fx, fy = foot(ph+off); k = ik(-14, bob+16, fx-6, fy-9, 78, 80, 1); limb(c, (-14, bob+16), k, 11, 8); limb(c, k, (fx-6, fy-9), 8, 5); blob(c, [(fx-14, fy-12), (fx+2, fy-14), (fx+22, fy-5), (fx+16, fy+1), (fx-14, fy+1)], .5); c.fill()
    c.save(); c.translate(0, bob); sw = math.sin(t*2.8)*4; c.move_to(40, -104); c.curve_to(48, -80, 36, -50, 26, -20); c.curve_to(26, 20, 26, 50, 24+sw*.4, 78); [c.line_to(x+sw*k, y) for x, y, k in ((12, 88, .5), (4, 76, .5), (-8, 92, .6), (-18, 78, .7), (-32, 94, .8), (-46, 78, 1))]; c.curve_to(-44, 20, -46, -30, -38, -62); c.curve_to(-26, -100, 4, -124, 30, -118); c.close_path(); c.fill()
    blob(c, [(24, -104), (16, -124), (24, -146), (44, -154), (62, -144), (66, -132), (76, -122), (66, -118), (68, -108), (72, -84), (58, -92), (44, -100)], .42); c.fill()
    st = (62+8*math.sin(ph), -52); limb(c, (28, -94), st, 9, 5); c.set_line_width(5.5); c.move_to(st[0]+2, st[1]-26); c.line_to(st[0]+16+6*math.sin(ph), 168-bob); c.stroke(); hand = (84, -74+math.sin(t*2.2)*2); limb(c, (30, -90), ((30+hand[0])/2, -62), 8, 6); limb(c, ((30+hand[0])/2, -62), hand, 6, 3.4); c.restore(); return hand[0], hand[1]+bob+3
KIRDAAR = {'dakiya': lambda c, ph, t: dakiya(c, ph, t, 1.), 'aurat': aurat, 'buzurg': buzurg}
def _jhoola_build():
    L = _raasta_build(); s, c = canvas(W, H); r = random.Random(4)
    c.move_to(-30, 1010); c.curve_to(40, 900, 22, 600, 8, 330); c.line_to(96, 300); c.curve_to(112, 600, 120, 860, 206, 1000); c.close_path(); c.fill(); c.set_line_width(38); c.move_to(50, 370); c.curve_to(150, 250, 330, 236, 560, 262); c.stroke(); c.set_line_width(22); c.move_to(540, 260); c.curve_to(610, 268, 660, 250, 760, 190); c.stroke(); bare_tree(c, 60, 340, 120, -1.9, 34, 3); bare_tree(c, 300, 246, 70, -1.35, 15, 8); bare_tree(c, 560, 262, 84, -1.15, 17, 12); bare_tree(c, 180, 268, 80, -1.75, 18, 6)
    fill_ridge(c, [(x, 930+10*math.sin(x/70)) for x in range(0, 740, 20)], H); grass(c, 0, W, lambda x: 930+10*math.sin(x/70), 8, 14, 44, 6); L['tree'] = paper(arr(s), '#0a0f2c', '#04061a', rim='#97a8e8', rim_a=.42, light=(.5, -.8), shadow=(8, 8, 16, .5), y0=200, y1=H, tex=4); return L
def _jhoola_frame(L, t, who='aurat', kab=1.9):
    img = L['sky'].copy(); over(img, L['c1'], 330-9*t, 320); over(img, L['h1'][:, 200:200+W]); over(img, L['h2'][:, 420:420+W]); fog(img, L['fog'], 90+t*20, 640, '#5b6fba', .3); px, py = 392, 252; A = .16+.20*smooth(t/2.2); a = A*math.sin(t*2.35+.6); R_ = 470; on = t >= kab
    s, c = canvas(W, H); c.translate(px, py); c.rotate(-a); c.set_line_width(5); [(c.move_to(k*46, 0), c.line_to(k*46, R_), c.stroke()) for k in (-1, 1)]; c.rectangle(-66, R_-3, 132, 13); c.fill()
    if on and who != 'khaali':
        h = R_; w = math.sin(t*2.35+1.6)*16; c.move_to(-40, h-4); c.curve_to(-56, h-60, -40, h-120, -22, h-150); c.line_to(22, h-150); c.curve_to(40, h-120, 56, h-60, 44, h-4); c.curve_to(60, h+50, 58+w*.3, h+120, 50+w, h+168); [c.line_to(50+w-13*i, h+168-(i % 2)*11) for i in range(1, 8)]; c.curve_to(-52+w*.3, h+110, -56, h+40, -40, h-4); c.close_path(); c.fill()
        blob(c, [(-30, h-150), (-36, h-196), (0, h-222), (36, h-196), (30, h-150), (0, h-138)], .45); c.fill(); [limb(c, (k*26, h-140), (k*47, h-196), 8, 5) for k in (-1, 1)]
        c.move_to(-34, h-190); c.curve_to(-46, h-140, -40+w*.4, h-70, -34+w*.6, h-28); c.line_to(34+w*.6, h-28); c.curve_to(40+w*.4, h-70, 46, h-140, 34, h-190); c.curve_to(20, h-226, -20, h-226, -34, h-190); c.fill()
    over(img, paper(arr(s), '#080b22', '#05071a', rim='#aab9f2', rim_a=.55, light=(.3, -.9), shadow=(0, 0, 8, .5), tex=3)); over(img, L['tree'])
    if on and who != 'khaali':
        k = smooth((t-kab-.5)/.18)
        if k > 0:
            for q in (-1, 1): ex, ey = px+(R_-186)*math.sin(a)+q*13*math.cos(a), py+(R_-186)*math.cos(a)-q*13*math.sin(a); light(img, ex, ey, 46, '#ff3a1c', .8*k, 2.); light(img, ex, ey, 11, '#ffd0a0', k, 1.)
    fog(img, L['fog'], 700+t*46, 850, '#4c60ae', .3); q = t-kab
    if -.09 < q < 0: img = (img*.12).astype(np.uint8)
    elif q >= 0: img = cv2.convertScaleAbs(img, alpha=1+1.1*math.exp(-q*8), beta=50*math.exp(-q*10))
    return img
class Drishya:
    def __init__(s, naam, o):
        s.n, s.o = naam, o; g = lambda *k: {x: o[x] for x in k if x in o}
        if naam == 'raasta': s.L = _raasta_build(); s.f = lambda t: _raasta_frame(s.L, t, o.get('kirdaar', 'dakiya'))
        elif naam == 'darwaaza': s.L = _dar_build(); s.f = lambda t: _dar_frame(s.L, t, o.get('cheez', 'chitthi'), o.get('pair', o.get('cheez') != 'haath'))
        elif naam == 'chitthi': s.L = _chi_build(**g('likha', 'mohar', 'ticket')); s.f = lambda t: _chi_frame(s.L, t, o.get('haath', True))
        elif naam == 'khidki': s.L = _khi_build(); s.f = lambda t: _khi_frame(s.L, t, o.get('kirdaar', 'dakiya'))
        elif naam == 'jhoola': s.L = _jhoola_build(); s.f = lambda t: _jhoola_frame(s.L, t, o.get('kirdaar', 'aurat'), o.get('kab', 1.9))
        elif naam == 'kuaan': import kuaan; s.L = kuaan.Kuaan(o); s.f = s.L.frame
        else: raise SystemExit(f'"{naam}" naam ka scene nahi hai. Ye hain: raasta, darwaaza, chitthi, khidki, jhoola, kuaan')
    def frame(s, t): return s.f(t)
MAAHAUL = {'neela': None, 'laal': [[.40, .10, .10], [.10, .50, .12], [.62, .22, .62]], 'hara': [[.42, .12, .06], [.42, .62, .10], [.16, .16, .66]], 'bhoora': [[.42, .16, .06], [.22, .52, .14], [.30, .30, .62]]}   # B,G,R ka mel
def maahaul(img, k): M = MAAHAUL[k]; return img if M is None else cv2.transform(img, np.float32(M))
