"""Mechanical quality gates. FAIL blocks a render; WARN needs a human look.
  qa.py reel.json             lint the plan
  qa.py reel.json reel.mp4    measure the finished file"""
import json, os, re, subprocess, sys
from zaroori import ffmpeg
def lint(path):
    r = json.load(open(path, encoding='utf-8')); base = os.path.dirname(os.path.abspath(path))
    fail, warn = [], []; sc = r.get('scenes') or []
    if not sc: return ['no scenes'], []
    end = 0.
    for i, d in enumerate(sc, 1):
        a, b = d['t']
        if abs(a-end) > .05: fail.append(f'scene {i}: starts at {a}, previous ends at {end}')
        if b <= a: fail.append(f'scene {i}: end is not after start')
        if b-a > 5.0: warn.append(f'scene {i}: {b-a:.1f}s is long; split it or add a timed event')
        if b-a < 2.0: warn.append(f'scene {i}: {b-a:.1f}s is too short to read')
        end = b
    place = lambda d: (d.get('jagah') or d.get('drishya'), d.get('camera'), tuple(k.get('naam') for k in d.get('kirdaar', []) if isinstance(k, dict)) if isinstance(d.get('kirdaar'), list) else d.get('kirdaar'))
    for i in range(1, len(sc)):
        if place(sc[i]) == place(sc[i-1]): warn.append(f'scenes {i} and {i+1} look the same; change camera or cast')
    for key in ('timing', 'audio'):
        if r.get(key) and not os.path.exists(os.path.join(base, r[key])): fail.append(f'{key} file missing: {r[key]}')
    if bool(r.get('timing')) != bool(r.get('audio')): warn.append('"audio" and "timing" normally go together')
    if not r.get('audio') and r.get('silent_ok') is not True: warn.append('no "audio" voiceover set; run reel.py voice lines.txt voice.mp3 first (or set "silent_ok": true)')
    lines = r.get('captions', [])
    if r.get('timing') and os.path.exists(os.path.join(base, r['timing'])):
        t = json.load(open(os.path.join(base, r['timing']), encoding='utf-8')); lines = t['lines']
        if t.get('andaza'): warn.append('voice had too few pauses; some caption times are estimates')
        if t['duration']+r.get('awaaz_shuru', 0) > end+.1: fail.append(f'voice ({t["duration"]}s) is longer than the scenes ({end}s)')
    elif not lines: fail.append('no captions and no timing file')
    for n, c in enumerate(lines, 1):
        w = c['text'].split()
        if len(w) > 7: warn.append(f'caption {n}: {len(w)} words (keep to 7 or fewer)')
        if sum(x.startswith('*') for x in w) > 2: warn.append(f'caption {n}: more than 2 highlighted words')
    # Hard Hook QA Gate (0-6s retention)
    if sc:
        s1 = sc[0]; s1_dur = s1['t'][1] - s1['t'][0]
        if s1_dur > 4.2: warn.append(f'hook scene 1 is {s1_dur:.1f}s (keep <= 4.2s for faster scroll-stop)')
        if r.get('world') == 'mythology':
            if s1.get('camera', 'push') == 'still': warn.append('hook scene 1 uses static camera "still"; switch to "push" for Frame-1 motion')
            if not s1.get('kirdaar') and not s1.get('cheez'): warn.append('hook scene 1 has no character or prop visible on Frame 1')
    if lines:
        first = lines[0].get('t', lines[0].get('start', 0))
        if first > .8: fail.append(f'hook starts too late at {first}s (must start <= 0.8s; target 0.25-0.35s)')
        elif first > .5: warn.append(f'first words arrive at {first}s; the hook should start by 0.35-0.5s')
        hook_txt = lines[0].get('text', '').replace('*', '').lower()
        for bad in ('hey guys', 'did you know', 'in this video', 'today we', 'hello friends', 'welcome back', 'namaste doston', 'aaj hum'):
            if bad in hook_txt: warn.append(f'hook uses banned filler opener "{bad}"; rewrite with immediate tension/curiosity')
    if r.get('watermark') in ('@your_handle', '@aapka_handle'): warn.append('watermark is still the placeholder')
    if end > 90: warn.append(f'{end:.0f}s is long for a Reel')
    # Script completeness / anti-skip sanity checks
    genre = str(r.get('genre') or r.get('world') or '').lower()
    total_words = sum(len(c.get('text', '').replace('*', '').split()) for c in lines)
    if genre == 'mythology' and (end < 35 or total_words < 80):
        warn.append(f'mythology reel looks short/incomplete ({end:.1f}s, {total_words} words); verify no key story beats were skipped (target 50-75s, 130-180 words)')
    elif genre == 'horror' and (len(lines) < 3 or end < 10):
        warn.append(f'horror reel looks abrupt ({end:.1f}s, {len(lines)} lines); keep full setup -> crack -> escalation -> twist')
    elif genre == 'learning' and (end < 20 or total_words < 50):
        warn.append(f'learning reel looks short ({end:.1f}s, {total_words} words); verify the HOW/WHY mechanism was not skipped')
    elif genre == 'cartoon' and (end < 15 or total_words < 35):
        warn.append(f'cartoon reel looks short ({end:.1f}s, {total_words} words); include setup, escalation, and punchline')
    return fail, warn
def measure(spec, mp4):
    r = json.load(open(spec, encoding='utf-8')); want = r['scenes'][-1]['t'][1]
    fail, warn = [], []
    if not os.path.exists(mp4): return ['no output file'], []
    p = subprocess.run([ffmpeg(), '-hide_banner', '-i', mp4, '-vf', 'blackdetect=d=0.3:pix_th=0.04,freezedetect=n=-60dB:d=1.5', '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True, errors='replace')
    log = p.stderr
    if p.returncode: return ['file does not decode'], []
    m = re.search(r'Duration: (\d+):(\d+):([\d.]+)', log)
    if m:
        dur = int(m[1])*3600+int(m[2])*60+float(m[3])
        if abs(dur-want) > .3: fail.append(f'duration {dur:.2f}s, planned {want}s')
    if not re.search(r'Video:.*\b1080x1920\b', log): fail.append('not 1080x1920')
    if 'Audio:' not in log: fail.append('no audio track')
    tail = log[log.rfind('Summary:'):]
    i = re.search(r'I:\s*(-?[\d.]+) LUFS', tail); pk = re.search(r'Peak:\s*(-?[\d.]+) dBFS', tail)
    target = -14 if r.get('audio') else -20
    if i and abs(float(i[1])-target) > 3: warn.append(f'loudness {i[1]} LUFS (target {target})')
    if pk and float(pk[1]) > -.5: warn.append(f'true peak {pk[1]} dBFS may clip')
    for x in re.findall(r'black_start:([\d.]+)', log):
        if .5 < float(x) < want-.6: warn.append(f'black frames at {x}s')
    for x in re.findall(r'freeze_start: ([\d.]+)', log): warn.append(f'picture holds still from {x}s')
    print(f'measured: loudness {i[1] if i else "?"} LUFS, peak {pk[1] if pk else "?"} dBFS')
    return fail, warn
if __name__ == '__main__':
    fail, warn = measure(*sys.argv[1:3]) if len(sys.argv) > 2 else lint(sys.argv[1])
    for x in fail: print('FAIL', x)
    for x in warn: print('WARN', x)
    print(f'{"check" if len(sys.argv) > 2 else "lint"}: {len(fail)} fail, {len(warn)} warn'); sys.exit(1 if fail else 0)
