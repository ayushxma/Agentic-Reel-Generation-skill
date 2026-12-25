from cfg import caption_y, watermark
from series import series_label
"""reel2d.py: 2D horror reel banata hai, reel.json se.

  python3 reel2d.py reel.json --sheet               har scene ki ek tasveer, ek saath
  python3 reel2d.py reel.json --dekho 1,4.5,8       sirf in second ki badi tasveerein
  python3 reel2d.py reel.json reel.mp4              poori reel, 1080x1920"""
import sys, os, json, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from chhaya import *
import caption as cap
from drishya import Drishya, maahaul, MAAHAUL
from jodo import chalao
class Reel:
    W, H = W, H
    def __init__(s, path, half=False):
        s.base = os.path.dirname(os.path.abspath(path)); s.r = r = json.load(open(path, encoding='utf-8')); s.fps = r.get('fps', 24); s.sc = r['scenes']; s.dur = s.sc[-1]['t'][1]; s.parts = [tuple(d['t']) for d in s.sc]; s.cur = None; last = 0; s.k = r.get('maahaul', 'neela')
        if s.k not in MAAHAUL: raise SystemExit('maahaul in mein se: '+', '.join(MAAHAUL))
        for i, d in enumerate(s.sc):
            if abs(d['t'][0]-last) > .05: print(f'dhyan dein: scene {i+1} ka shuru aur pichhle ka ant nahi milta')
            last = d['t'][1]
        s.lines, s.c = cap.taiyaar(r, s.base, W, H*caption_y(r), W*r.get('caption_size', .133), s.parts); random.seed(2)
    def frame(s, T):
        k = next((i for i, d in enumerate(s.sc) if d['t'][0] <= T < d['t'][1]), len(s.sc)-1); d = s.sc[k]
        if s.cur is None or s.cur[0] != k: s.cur = (k, s.khud(d['drishya'])(d) if ':' in d['drishya'] else Drishya(d['drishya'], d))
        t = T-d['t'][0]; img = maahaul(s.cur[1].frame(t), d.get('maahaul', s.k)); a = 1.
        if T < .17: a = .35+T*4
        if T > s.dur-.25: a = smooth((s.dur-T)/.25)
        if a < 1: img = cv2.convertScaleAbs(img, alpha=max(0, a))
        cap.draw_all(s.c, img, T, s.lines)
        if watermark(s.r): cap.watermark(img, watermark(s.r), .3)
        if series_label(s.r): cap.watermark(img, series_label(s.r), .45, True)
        return finish(img, noise=1.8)
    def files(s, i): n = s.sc[i]['drishya']; return [os.path.join(s.base, n.split(':')[0]+'.py')] if ':' in n else []
    def khud(s, n):
        """"khud:Kuaan" -> reel.json ke paas wali khud.py se class Kuaan"""
        m, c = n.split(':'); sys.path.insert(0, s.base); import importlib; return getattr(importlib.import_module(m), c)
    @property
    def ambience(s): return [['goonj', 0, s.dur, 1], ['hawa', 0, s.dur, 1]]
if __name__ == '__main__': chalao(Reel, os.path.abspath(__file__), __doc__, (1080, 1920))
