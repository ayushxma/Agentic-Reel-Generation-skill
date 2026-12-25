from cfg import load_config
AUDIO_CFG = load_config("audio")
"""jodo.py: har shot alag file mein banta hai, phir sab judte hain aur awaaz + background music lagti hai.
Beech mein ruk jaye to wahi command dobara chalayein: jo hisse ban chuke hain wo dobara nahi bante."""
import hashlib, json, os, subprocess, sys, tempfile, time, wave
from zaroori import ffmpeg, np, cv2
import dhwani


def _run(c):
    r = subprocess.run([ffmpeg(), '-y', '-loglevel', 'error', *c], capture_output=True, text=True)
    if r.returncode:
        raise SystemExit('ffmpeg ruk gaya: '+r.stderr[-600:])


def hissa(R, i, out, crf=18, size=None):
    """ek shot ke frames -> mp4"""
    a, b = R.parts[i]
    f0, f1 = int(round(a*R.fps)), int(round(b*R.fps))
    tmp = out+'.tmp.mp4'
    vf = ['-vf', f'scale={size[0]}:{size[1]}:flags=lanczos'] if size and size != (R.W, R.H) else []
    p = subprocess.Popen(
        [ffmpeg(), '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24',
         '-s', f'{R.W}x{R.H}', '-r', str(R.fps), '-i', '-', *vf,
         '-c:v', 'libx264', '-preset', 'medium', '-crf', str(crf),
         '-maxrate', '10M', '-bufsize', '20M', '-pix_fmt', 'yuv420p',
         '-video_track_timescale', '90000', tmp],
        stdin=subprocess.PIPE
    )
    for f in range(f0, f1):
        p.stdin.write(cv2.cvtColor(R.frame(f/R.fps), cv2.COLOR_BGR2RGB).tobytes())
    p.stdin.close()
    if p.wait():
        raise SystemExit('ffmpeg ruk gaya')
    os.replace(tmp, out)


def _key(R, i, extra):
    h = hashlib.sha1(json.dumps([R.r, R.lines, R.parts[i], R.W, R.H, extra], sort_keys=True, ensure_ascii=False, default=str).encode())
    for f in sorted({p for p in R.files(i)}):
        h.update(open(f, 'rb').read())
    d = os.path.dirname(os.path.abspath(__file__))
    [h.update(open(os.path.join(d, f), 'rb').read()) for f in sorted(os.listdir(d)) if f.endswith('.py')]
    return h.hexdigest()[:12]


def _resolve_audio_layers(r, default_amb, dur):
    """Combine explicit ambience with genre-matched background music (auto-on unless bgm:false)."""
    amb = list(r.get('ambience', default_amb) or [])
    bgm_val = r.get('bgm', 'auto')
    if bgm_val is False or bgm_val == 'none':
        return amb
    has_bgm = any(isinstance(it, (list, tuple)) and it and str(it[0]).startswith('bgm_') for it in amb)
    if not has_bgm:
        if bgm_val in (None, True, 'auto'):
            key = str(r.get('genre') or r.get('world') or 'mythology').lower()
            bgm_name = dhwani.DEFAULT_BGM.get(key, 'bgm_mythology')
        else:
            bgm_name = str(bgm_val)
        level = float(r.get('bgm_level', 0.85))
        amb.append([bgm_name, 0, dur, level])
    return amb


def banao(R, script, path, out, crf=18, size=None, flags=()):
    """saare shot, ek saath utne jitne cpu hain"""
    d = os.path.join(os.path.dirname(os.path.abspath(out)), '.hisse')
    os.makedirs(d, exist_ok=True)
    F = [os.path.join(d, f'{i+1:02d}-{_key(R, i, [crf, size])}.mp4') for i in range(len(R.parts))]
    left = [i for i in range(len(F)) if not os.path.exists(F[i])]
    run = {}
    N = max(1, os.cpu_count() or 1)
    done = len(F)-len(left)
    t0 = time.time()
    if done:
        print(f'{done} shot pehle se bane hue hain')
    while left or run:
        while left and len(run) < N:
            i = left.pop(0)
            run[i] = subprocess.Popen([sys.executable, script, path, '--hissa', str(i), F[i], *flags])
        for i, p in list(run.items()):
            if p.poll() is not None:
                if p.returncode:
                    [q.kill() for q in run.values()]
                    raise SystemExit(f'shot {i+1} nahi bana, upar ki line dekhein')
                del run[i]
                done += 1
                print(f'shot {i+1} bana  ({done}/{len(F)}, {time.time()-t0:.0f} second)', flush=True)
        time.sleep(.1)
    l = os.path.join(d, 'list.txt')
    open(l, 'w').write(''.join(f"file '{os.path.basename(f)}'\n" for f in F))
    v = os.path.join(d, 'video.mp4')
    _run(['-f', 'concat', '-safe', '0', '-i', l, '-c', 'copy', v])
    r = R.r
    layers = _resolve_audio_layers(r, R.ambience, R.dur)
    awaaz(v, out, R.dur, os.path.join(R.base, r['audio']) if r.get('audio') else None, layers, r.get('awaaz_shuru', 0))
    print('ban gaya:', out)


def awaaz(video, out, dur, voice=None, amb=(), at=0.):
    """video + awaaz + background music (auto-ducked under voice)"""
    a = os.path.join(tempfile.mkdtemp(), 'a.wav')
    y = dhwani.mix(dur, amb or [])
    w = wave.open(a, 'wb')
    w.setnchannels(1)
    w.setsampwidth(2)
    w.setframerate(dhwani.SR)
    w.writeframes((y*32767).astype('<i2').tobytes())
    w.close()
    c = ['-i', video, '-i', a]
    if voice:
        # Sidechain-duck the BGM/ambience under the voiceover so speech stays crystal clear
        c += [
            '-i', voice,
            '-filter_complex',
            (
                f'[2:a]aresample=44100,aformat=channel_layouts=mono,'
                f'loudnorm=I=-15:TP=-1.5:LRA=9,aresample=44100,'
                f'adelay={int(at*1000)}:all=1,apad,asplit=2[v][vsc];'
                f'[1:a][vsc]sidechaincompress=threshold=0.04:ratio=5:attack=40:release=320[bed];'
                f'[bed][v]amix=inputs=2:duration=first:normalize=0,'
                f'loudnorm=I={AUDIO_CFG["voice_lufs_target"]}:TP={AUDIO_CFG["true_peak_max_dbfs"]}:LRA=11,aresample=44100[o]' 
            ),
            '-map', '0:v', '-map', '[o]'
        ]
    else:
        c += ['-filter_complex', f'[1:a]loudnorm=I={AUDIO_CFG["ambience_only_lufs_target"]}:TP={min(-2, AUDIO_CFG["true_peak_max_dbfs"])}:LRA=11,aresample=44100[o]', '-map', '0:v', '-map', '[o]']
    _run(c+['-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-ar', '44100', '-ac', '2', '-t', f'{dur:.3f}', '-movflags', '+faststart', out])


def sheet(R, times, out='dekho.jpg', h=520, cols=6, tag=None):
    """kai second ki tasveerein ek saath, number ke saath"""
    F = []
    for n, t in enumerate(times):
        f = R.frame(t)
        f = cv2.resize(f, (int(f.shape[1]*h/f.shape[0]), h), interpolation=cv2.INTER_AREA)
        s = (f'{tag[n]}  ' if tag else '')+f'{t:.1f}s'
        y = f.shape[0]
        cv2.rectangle(f, (0, y-27), (13+11*len(s), y), (0, 0, 0), -1)
        cv2.putText(f, s, (7, y-8), cv2.FONT_HERSHEY_SIMPLEX, .58, (255, 255, 255), 1, cv2.LINE_AA)
        F.append(f)
    while len(F) % cols and len(F) > cols:
        F.append(np.zeros_like(F[0]))
    cols = min(cols, len(F))
    cv2.imwrite(out, np.vstack([np.hstack(F[i:i+cols]) for i in range(0, len(F), cols)]), [cv2.IMWRITE_JPEG_QUALITY, 88])
    print(out, 'mein', len(times), 'tasveerein')


def chalao(Reel, script, doc, size=None):
    """command line, dono engine ke liye"""
    a = sys.argv[1:]
    if len(a) < 2:
        raise SystemExit(doc)
    half = '--chhota' in a
    R = Reel(a[0], half)
    fl = ['--chhota'] if half else []
    size = None if half else size
    if a[1] == '--hissa':
        cv2.setNumThreads(1)
        hissa(R, int(a[2]), a[3], R.r.get('crf', 18), size)
    elif a[1] == '--dekho':
        sheet(R, [float(t) for t in a[2].split(',')], h=860)
    elif a[1] == '--sheet':
        sheet(R, [p[0]+(p[1]-p[0])*.62 for p in R.parts], tag=[f'shot {i+1}' for i in range(len(R.parts))])
    else:
        banao(R, script, a[0], a[1], R.r.get('crf', 18), size, fl)
