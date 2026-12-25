"""awaaz.py: awaaz ki file aur script ki lines se har line aur har shabd ka samay nikaalta hai.
Claude awaaz sun nahi sakta, isliye ye file pause dhoondhkar lines ko unse milati hai.

  python3 awaaz.py awaaz.mp3 lines.txt samay.json

lines.txt: har caption ki line alag. Jo tags [whispers] jaise hain unhe hata dein.
"""
import sys, json, re, subprocess
from zaroori import np, ffmpeg
SR = 16000
def load(path, sr=SR): return np.frombuffer(subprocess.run([ffmpeg(), '-loglevel', 'error', '-i', path, '-ac', '1', '-ar', str(sr), '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32).copy()
def speech(x, sr=SR):
    """10 ms ke tukdon mein: bol raha hai ya chup"""
    h = sr//100; n = len(x)//h; e = np.sqrt(np.mean(x[:n*h].reshape(n, h)**2, 1)+1e-12); e = np.convolve(e, np.ones(3)/3, 'same'); db = 20*np.log10(e+1e-9); lo, hi = np.percentile(db, 8), np.percentile(db, 96)
    on = db > max(lo+min(12, (hi-lo)*.35), hi-34)
    def fill(a, v, m):
        i = 0
        while i < len(a):
            j = i
            while j < len(a) and a[j] == a[i]: j += 1
            if a[i] == v and j-i < m and i > 0 and j < len(a): a[i:j] = not v
            i = j
        return a
    return fill(fill(on.copy(), False, 7), True, 5)
def akshar(w):
    """bolne mein kitna samay lagega, iska andaza"""
    w = w.replace('*', ''); d = len(re.findall(r'[\u0904-\u0939\u0958-\u0961]', w)); d -= len(re.findall('\u094d', w))*.6; d += len(re.findall('[\u093e-\u094c]', w))*.35
    e = len(re.findall(r'[aeiouy]+', w.lower()))+.25*len(re.findall(r'[bcdfghjklmnpqrstvwxz]', w.lower())); return max(.6, d+e)
def align(x, lines, sr=SR):
    on = speech(x, sr); idx = np.flatnonzero(on)
    if not len(idx): raise SystemExit('Awaaz ki file mein aawaaz nahi mili.')
    a, b = idx[0], idx[-1]+1; cum = np.concatenate([[0], np.cumsum(on)]).astype(np.float64); sil = []; i = a
    while i < b:
        if not on[i]:
            j = i
            while j < b and not on[j]: j += 1
            sil.append((i, j)); i = j
        else: i += 1
    ws = [l.split() for l in lines]; wt = [sum(akshar(w) for w in l) for l in ws]; tot = cum[b]-cum[a]; E = np.cumsum(wt)/sum(wt)*tot; N = len(lines); avg = tot/N
    cand = [(cum[i]-cum[a], (j-i)/100., i, j) for i, j in sil]; M = len(cand); INF = 1e18; cost = np.full((N, M+1), INF); prev = np.zeros((N, M+1), int); cost[0, 0] = 0
    # har line ki seema ek pause par; do lines ek hi pause nahi le saktin
    best = np.full((N, M+1), INF); best[0, 0] = 0; back = {}
    for j in range(1, N):
        for m in range(j, M+1):
            p, d, _, _ = cand[m-1]; lo = best[j-1, :m]; k = None; bv = INF
            for q in range(j-1, m):
                if best[j-1, q] >= INF: continue
                p0 = cand[q-1][0] if q else 0; ln = p-p0; ex = E[j-1]-(E[j-2] if j > 1 else 0); v = best[j-1, q]+((ln-ex)/(.22*avg+.25*ex))**2
                if v < bv: bv, k = v, q
            if k is not None: best[j, m] = bv+.6*((p-E[j-1])/(.9*avg))**2-2.2*min(d, .8); back[j, m] = k
    cuts = []
    if N > 1:
        end = [best[N-1, m]+(((tot-cand[m-1][0])-(E[-1]-E[-2]))/(.22*avg+.25*(E[-1]-E[-2])))**2 if m and best[N-1, m] < INF else INF for m in range(M+1)]; m = int(np.argmin(end))
        if end[m] < INF:
            for j in range(N-1, 0, -1): cuts.append(cand[m-1][2:4]); m = back[j, m]
            cuts = cuts[::-1]
        else:   # pause kam hain: andaze se baanto
            t2 = lambda s: int(np.searchsorted(cum, cum[a]+s)); cuts = [(t2(E[j]), t2(E[j])) for j in range(N-1)]
    st = [a]+[c[1] for c in cuts]; en = [c[0] for c in cuts]+[b]; out = []
    for l, w, s, e in zip(lines, ws, st, en):
        t = cum[e]-cum[s]; f = np.concatenate([[0], np.cumsum([akshar(z) for z in w])]); f = f/f[-1]*t; tm = [int(np.searchsorted(cum, cum[s]+q+.5))-1 for q in f[:-1]]
        out.append({'text': l, 'start': round(s/100, 2), 'end': round(e/100, 2), 'words': [{'w': z, 't': round(max(s, q)/100, 2)} for z, q in zip(w, tm)]})
    return {'duration': round(len(x)/sr, 2), 'andaza': len(cand) < N-1, 'lines': out}
def zor(path, fps, n):
    """har frame par awaaz kitni khuli hai, 0-1"""
    x = load(path); h = SR/fps; e = np.array([np.sqrt(np.mean(x[int(i*h):int((i+1)*h)]**2)+1e-12) if int(i*h) < len(x) else 0 for i in range(n)]); hi = np.percentile(e[e > e.max()*.05], 88) if e.max() > 0 else 1.; e = np.clip(e/hi, 0, 1.15)**.8; o = np.zeros(n); v = 0.
    for i in range(n): v = v+(e[i]-v)*(.75 if e[i] > v else .42); o[i] = v
    return np.clip(o*1.05-.07, 0, 1)
def main():
    if len(sys.argv) < 4: raise SystemExit(__doc__)
    lines = [re.sub(r'\[[^\]]*\]', '', l).strip() for l in open(sys.argv[2], encoding='utf-8')]; lines = [l for l in lines if l]; r = align(load(sys.argv[1]), lines); json.dump(r, open(sys.argv[3], 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    for l in r['lines']: print(f"{l['start']:6.2f} - {l['end']:6.2f}  {l['text']}")
    print('kul', r['duration'], 'second'+(' | dhyan dein: pause kam mile, kuch samay andaze se hai' if r['andaza'] else ''))
if __name__ == '__main__': main()
