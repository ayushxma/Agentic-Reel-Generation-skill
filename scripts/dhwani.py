"""Maahaul ki halki aawaazein aur genre-matched background music (BGM), sab code se bana (copyright free).
SFX/Ambience: hawa, goonj, dhadkan, dastak, ghanti, baarish.
BGM beds: bgm_horror, bgm_mythology, bgm_learning, bgm_cartoon.
Whoosh ya riser jaisi nakli aawaaz jaan-boojhkar nahi hai."""
from zaroori import np
SR = 44100


def _band(n, lo, hi, seed):
    r = np.random.default_rng(seed)
    f = np.fft.rfft(r.normal(0, 1, n))
    q = np.fft.rfftfreq(n, 1/SR)
    w = 1/(1+(lo/np.maximum(q, 1))**4)/(1+(q/hi)**4)
    y = np.fft.irfft(f*w/np.sqrt(np.maximum(q, 20)), n)
    return y/(np.abs(y).max()+1e-9)


def _slow(n, per, seed, lo=.35):
    r = np.random.default_rng(seed)
    k = max(4, int(n/SR/per)+3)
    p = r.uniform(lo, 1, k)
    return np.interp(np.arange(n), np.linspace(0, n, k), p)


def _env_ad(n, attack=0.02, decay=1.0):
    t = np.arange(n)/SR
    att = np.minimum(1.0, t/max(attack, 1e-4))
    return att*np.exp(-t/max(decay, 1e-3))


def hawa(d, seed=1):
    n = int(d*SR)
    return _band(n, 140, 780, seed)*_slow(n, 1.6, seed+1)*.8


def goonj(d, seed=2):
    n = int(d*SR)
    t = np.arange(n)/SR
    y = sum(a*np.sin(2*np.pi*f*t+p) for f, a, p in (
        (43.6, .9, 0), (44.1, .7, 1), (65.4, .5, 2), (87.6, .28, .4), (130.2, .12, 1.7)
    ))
    return y/2.6*_slow(n, 2.7, seed, .55)


def baarish(d, seed=3):
    n = int(d*SR)
    return _band(n, 900, 7000, seed)*.7*_slow(n, 2.2, seed, .7)


def dhadkan(d, seed=4, bpm=66):
    n = int(d*SR)
    y = np.zeros(n+SR)
    t = np.arange(int(.22*SR))/SR
    b = np.sin(2*np.pi*(62-60*t)*t)*np.exp(-t*21)
    per = 60/bpm
    k = 0.
    while k < d:
        i = int(k*SR)
        y[i:i+len(b)] += b
        j = i+int(.27*SR)
        y[j:j+len(b)] += b*.62
        k += per
    return y[:n]


def dastak(d=1.4, seed=5, n_=3):
    y = np.zeros(int(d*SR)+SR)
    r = np.random.default_rng(seed)
    t = np.arange(int(.3*SR))/SR
    for i in range(n_):
        k = int((i*.29+r.uniform(-.01, .01))*SR)
        b = (
            np.sin(2*np.pi*118*t)*.9
            + np.sin(2*np.pi*203*t)*.5
            + np.sin(2*np.pi*377*t)*.22
        )*np.exp(-t*34)+r.normal(0, 1, len(t))*np.exp(-t*190)*.35
        y[k:k+len(b)] += b*(1 if i < n_-1 else 1.25)
    return y[:int(d*SR)]


def ghanti(d=4., seed=6):
    t = np.arange(int(d*SR))/SR
    return sum(
        a*np.sin(2*np.pi*392*f*t)*np.exp(-t*k)
        for f, a, k in ((.5, .5, .7), (1, 1, 1.), (1.19, .55, 1.4), (1.5, .4, 1.7), (2, .5, 2.1), (2.74, .28, 3.), (3.76, .16, 4.4))
    )/3


def _pluck(freq, dur, bright=0.35):
    n = int(dur*SR)
    t = np.arange(n)/SR
    y = (
        np.sin(2*np.pi*freq*t)
        + bright*np.sin(2*np.pi*freq*2*t)*np.exp(-t*4.5)
        + (bright*.45)*np.sin(2*np.pi*freq*3*t)*np.exp(-t*7.5)
    )
    return y*_env_ad(n, 0.012, dur*0.48)


def _pad(freqs, dur, vib_hz=0.18, seed=10):
    n = int(dur*SR)
    t = np.arange(n)/SR
    y = np.zeros(n, np.float64)
    for idx, f in enumerate(freqs):
        wob = 1.0 + 0.0028*np.sin(2*np.pi*(vib_hz+idx*0.05)*t + idx)
        phase = 2*np.pi*np.cumsum(f*wob)/SR
        y += np.sin(phase) + 0.25*np.sin(2*phase)
    return (y/max(len(freqs), 1))*_slow(n, 3.2, seed, 0.65)


def bgm_horror(d, seed=21):
    """Dark minor sub-drone + sparse eerie music-box plucks + slow pulse."""
    n = int(d*SR)
    t = np.arange(n)/SR
    drone = _pad([55.0, 55.4, 82.41, 110.0], d, vib_hz=0.14, seed=seed)*0.52
    breath = _band(n, 110, 520, seed+1)*_slow(n, 2.4, seed+2, 0.25)*0.18
    # Sparse eerie plucks (A minor + minor 2nd tension: A4, Bb4, E5, C5)
    notes = [440.0, 466.16, 659.25, 523.25, 440.0, 622.25]
    r = np.random.default_rng(seed+3)
    plucks = np.zeros(n, np.float64)
    k = 1.2
    while k < d - 0.8:
        freq = notes[int(r.integers(0, len(notes)))]
        p = _pluck(freq, min(2.4, d-k), bright=0.45)*0.16
        i = int(k*SR)
        plucks[i:i+len(p)] += p[:max(0, n-i)]
        k += float(r.uniform(2.6, 4.4))
    # Subtle low heartbeat undertone in second half
    pulse = np.zeros(n, np.float64)
    half = int(n*0.45)
    if n - half > SR:
        hb = dhadkan((n-half)/SR, seed+4, bpm=60)*0.18
        pulse[half:half+len(hb)] += hb[:n-half]
    y = drone + breath + plucks + pulse
    return y/(np.abs(y).max()+1e-9)


def bgm_mythology(d, seed=31):
    """Warm tanpura drone (Sa-Pa-Sa) + gentle bansuri-like pentatonic phrases + soft chimes."""
    n = int(d*SR)
    # Sa = C3 (130.81), Pa = G3 (196.0), Sa4 (261.63)
    tanpura = _pad([130.81, 196.0, 261.63, 130.5], d, vib_hz=0.22, seed=seed)*0.55
    # Gentle Bhupali/pentatonic melody (C4 D4 E4 G4 A4 C5)
    scale = [261.63, 293.66, 329.63, 392.0, 440.0, 523.25]
    melody = np.zeros(n, np.float64)
    r = np.random.default_rng(seed+1)
    k = 0.6
    idx = 0
    while k < d - 0.6:
        dur = float(r.uniform(1.6, 2.8))
        freq = scale[idx % len(scale)]
        idx += int(r.choice([1, 1, 2, -1]))
        idx = max(0, min(len(scale)-1, idx))
        nn = min(int(dur*SR), n-int(k*SR))
        if nn > 64:
            tt = np.arange(nn)/SR
            flute = (np.sin(2*np.pi*freq*tt)+0.18*np.sin(4*np.pi*freq*tt))
            env = np.sin(np.pi*tt/max(tt[-1], 1e-3))**1.4
            i = int(k*SR)
            melody[i:i+nn] += flute*env*0.22
        k += dur*0.85
    # Opening and soft periodic temple bell shimmer
    bell_layer = np.zeros(n, np.float64)
    for bt in (0.15, max(0.2, d*0.55), max(0.2, d-3.2)):
        if bt < d - 0.5:
            b = ghanti(min(3.5, d-bt), seed+2)*0.16
            i = int(bt*SR)
            bell_layer[i:i+len(b)] += b[:max(0, n-i)]
    y = tanpura + melody + bell_layer
    return y/(np.abs(y).max()+1e-9)


def bgm_learning(d, seed=41):
    """Clean, curious modern ambient pad + gentle rhythmic pluck arpeggio."""
    n = int(d*SR)
    chords = [
        [220.0, 261.63, 329.63],  # Am
        [174.61, 220.0, 261.63],  # F
        [130.81, 196.0, 261.63],  # C
        [196.0, 246.94, 293.66],  # G
    ]
    pad = np.zeros(n, np.float64)
    arp = np.zeros(n, np.float64)
    bar = 4.0
    pos = 0.0
    ci = 0
    while pos < d:
        dur = min(bar, d-pos)
        i = int(pos*SR)
        ch = chords[ci % len(chords)]
        seg = _pad(ch, dur, vib_hz=0.16, seed=seed+ci)*0.40
        pad[i:i+len(seg)] += seg[:max(0, n-i)]
        step = 0.5
        s = 0.0
        ni = 0
        while s < dur - 0.1:
            freq = ch[ni % len(ch)]*2.0
            p = _pluck(freq, min(0.85, d-(pos+s)), bright=0.3)*0.18
            j = int((pos+s)*SR)
            arp[j:j+len(p)] += p[:max(0, n-j)]
            s += step
            ni += 1
        pos += bar
        ci += 1
    y = pad + arp
    return y/(np.abs(y).max()+1e-9)


def bgm_cartoon(d, seed=51):
    """Bouncy, playful major-key plucked marimba groove."""
    n = int(d*SR)
    notes = [261.63, 329.63, 392.0, 523.25, 440.0, 392.0, 329.63, 293.66]
    y = np.zeros(n, np.float64)
    step = 0.34
    k = 0.0
    i = 0
    while k < d - 0.1:
        f = notes[i % len(notes)]
        p = _pluck(f, min(0.42, d-k), bright=0.5)*0.45
        pos = int(k*SR)
        y[pos:pos+len(p)] += p[:max(0, n-pos)]
        if i % 2 == 0:
            bass = _pluck(f*0.5, min(0.48, d-k), bright=0.15)*0.28
            y[pos:pos+len(bass)] += bass[:max(0, n-pos)]
        k += step
        i += 1
    return y/(np.abs(y).max()+1e-9)


NAAM = {
    'hawa': hawa,
    'goonj': goonj,
    'baarish': baarish,
    'dhadkan': dhadkan,
    'dastak': dastak,
    'ghanti': ghanti,
    'bgm_horror': bgm_horror,
    'bgm_mythology': bgm_mythology,
    'bgm_learning': bgm_learning,
    'bgm_cartoon': bgm_cartoon,
}

LEVEL = {
    'hawa': .05,
    'goonj': .10,
    'baarish': .05,
    'dhadkan': .22,
    'dastak': .30,
    'ghanti': .12,
    'bgm_horror': .18,
    'bgm_mythology': .16,
    'bgm_learning': .15,
    'bgm_cartoon': .15,
}

DEFAULT_BGM = {
    'horror': 'bgm_horror',
    'mythology': 'bgm_mythology',
    'learning': 'bgm_learning',
    'cartoon': 'bgm_cartoon',
}


def mix(total, items):
    """items: [naam, shuru, ant ya null, zor 0-1.5]"""
    y = np.zeros(int(total*SR)+1, np.float64)
    for i, it in enumerate(items):
        nm, a = it[0], float(it[1])
        b = it[2] if len(it) > 2 and it[2] is not None else None
        g = it[3] if len(it) > 3 else 1.
        if nm not in NAAM:
            raise SystemExit(f'"{nm}" naam ki aawaaz nahi hai. Ye hain: '+', '.join(NAAM))
        z = (NAAM[nm]((b-a), i+1) if b else NAAM[nm]())*LEVEL[nm]*g
        k = int(a*SR)
        f = min(len(z)//3, int(.6*SR))
        if b and f > 0:
            z[:f] *= np.linspace(0, 1, f)
            z[-f:] *= np.linspace(1, 0, f)
        z = z[:max(0, len(y)-k)]
        y[k:k+len(z)] += z
    return np.clip(y, -1, 1).astype(np.float32)
