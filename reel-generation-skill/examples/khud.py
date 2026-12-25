"""Apni cheez kaise jodte hain: Hanuman ji suraj ki taraf udte hain.
reel.json ke scene mein:  "khud": "khud:SurajKiOr"  (jagah aakash, kirdaar khaali)"""
from katha import *
class SurajKiOr(Scene):
    def frame(s, T, e=0.):
        t = T-s.a; u = smooth(t/(s.b-s.a)); img = super().frame(T, e); B = Kalam(W, H, s.st, s.z); T_ = s.st['sona']
        for i in range(10):                                        # hawa ki lakeerein
            q = (t*.9+i*.1) % 1; B.lakeer([(120+i*96, 1500-q*1300), (90+i*96, 1620-q*1300)], s.st['malai'], 5, a=.6*(1-q))
        img = over(img, B.arr())
        K = s.__dict__.setdefault('udaan', Kirdaar('vanar', s.st, s.z*1.15, 1)); f = K.frame(t, 'haath_upar')
        h, w = f.shape[:2]; f = cv2.warpAffine(f, cv2.getRotationMatrix2D((w/2, h*.55), -34-5*math.sin(t*2), .92), (w, h))      # poora shareer aage jhuka
        return s.par(img, f, .6, u, t, 60+190*u+math.sin(t*2)*8, 760-330*u)
