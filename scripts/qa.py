"""Mechanical quality gates. FAIL blocks a render; WARN needs a human look.
  qa.py reel.json             lint the plan
  qa.py reel.json reel.mp4    measure the finished file"""
import json, os, re, subprocess, sys
from cfg import load_config, caption_y
from series import identity, load_bible

audio_cfg = load_config("audio")
captions_cfg = load_config("captions")
quality_cfg = load_config("quality")
zone_cfg = load_config("safe_zone")
def check_style_lock(spec, base, fail, required=False):
    cfg = load_config("style_lock")
    if not cfg["enabled"]:
        return
    lock_name = spec.get("style_lock")
    if not lock_name:
        if not required: return
        fail.append('style_lock is required; point to the approved lock JSON')
        return
    lock_path = os.path.join(base, lock_name)
    if not os.path.isfile(lock_path):
        fail.append('style lock file missing')
        return
    with open(lock_path, encoding="utf-8") as f:
        lock = json.load(f)
    requests = []
    request_path = os.path.join(base, spec.get("style_change_requests", "style-change-requests.jsonl"))
    if os.path.isfile(request_path):
        with open(request_path, encoding="utf-8") as f:
            requests = [json.loads(line) for line in f if line.strip()]
    for scene in spec.get("scenes", []):
        if "style" in cfg["locked_fields"] and "style" in scene and scene["style"] != spec.get("style"):
            fail.append("scene style differs from the approved reel style")
    for field in cfg["locked_fields"]:
        if field not in lock:
            fail.append(f"style lock missing {field}")
            continue
        if spec.get(field) != lock[field]:
            approved = any(q.get("status") == "approved" and q.get("field") == field
                           and q.get("old_value") == lock[field]
                           and q.get("new_value") == spec.get(field)
                           and q.get("approved_by") for q in requests)
            if not approved:
                fail.append(f"unapproved style change: {field}")

def lint(path, require_style_lock=False):
    with open(path, encoding='utf-8') as handle:
        r = json.load(handle)
    base = os.path.dirname(os.path.abspath(path))
    fail, warn = [], []; sc = r.get('scenes') or []
    if not sc: return ['no scenes'], []
    try:
        sid, part = identity(r)
        if sid:
            load_bible(sid)
    except (ValueError, OSError) as exc:
        fail.append(str(exc))
    genre = str(r.get('genre') or r.get('world') or '').lower()
    limits = captions_cfg["word_limits"].get(genre, captions_cfg["word_limits"]["default"])
    y = caption_y(r)
    if not zone_cfg["caption_y_min"] <= y <= zone_cfg["caption_y_max"]:
        fail.append("caption_y outside configured safe zone")
    if y > zone_cfg["ui_overlap_warning_below"]:
        warn.append("captions may overlap platform UI; inspect preview")
    check_style_lock(r, base, fail, require_style_lock)
    end = 0.
    for i, d in enumerate(sc, 1):
        a, b = d['t']
        if abs(a-end) > .05: fail.append(f'scene {i}: starts at {a}, previous ends at {end}')
        if b <= a: fail.append(f'scene {i}: end is not after start')
        if b-a > quality_cfg["scene_max_seconds_before_warning"]: warn.append(f'scene {i}: {b-a:.1f}s is long; split it or add a timed event')
        if b-a < quality_cfg["scene_min_seconds_before_warning"]: warn.append(f'scene {i}: {b-a:.1f}s is too short to read')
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
        with open(os.path.join(base, r['timing']), encoding='utf-8') as handle:
            t = json.load(handle)
        lines = t['lines']
        if t.get('andaza'): warn.append('voice had too few pauses; some caption times are estimates')
        if t['duration']+r.get('awaaz_shuru', 0) > end+quality_cfg["voice_duration_tolerance_seconds"]: fail.append(f'voice ({t["duration"]}s) is longer than the scenes ({end}s)')
    elif not lines: fail.append('no captions and no timing file')
    for n, c in enumerate(lines, 1):
        start = c.get("t", c.get("start"))
        stop = c.get("end")
        if stop is None and n < len(lines):
            stop = lines[n].get("t", lines[n].get("start"))
        if start is not None and stop is not None and stop-start < captions_cfg["min_cue_duration_s"]:
            warn.append(f"caption {n}: short display time; inspect readability")
        w = c['text'].split()
        if len(w) > limits["max"]: warn.append(f'caption {n}: {len(w)} words (keep within configured word limit)')
        if len(w) < limits["min"]:
            warn.append(f"caption {n}: fewer than configured minimum words")
        if sum(x.startswith('*') for x in w) > captions_cfg["max_highlights"]: warn.append(f'caption {n}: more than 2 highlighted words')
    # Hard Hook QA Gate (0-6s retention)
    if sc:
        s1 = sc[0]; s1_dur = s1['t'][1] - s1['t'][0]
        if s1_dur > quality_cfg["hook_scene_max_seconds"]: warn.append(f'hook scene 1 is {s1_dur:.1f}s (keep <= 4.2s for faster scroll-stop)')
        if r.get('world') == 'mythology':
            if s1.get('camera', 'push') == 'still': warn.append('hook scene 1 uses static camera "still"; switch to "push" for Frame-1 motion')
            if not s1.get('kirdaar') and not s1.get('cheez'): warn.append('hook scene 1 has no character or prop visible on Frame 1')
    if lines:
        first = lines[0].get('t', lines[0].get('start', 0))
        if first > captions_cfg["first_caption_max_seconds"]: fail.append(f'hook starts too late at {first}s (must start <= 0.8s; target 0.25-0.35s)')
        elif first > .5: warn.append(f'first words arrive at {first}s; the hook should start by 0.35-0.5s')
        hook_txt = lines[0].get('text', '').replace('*', '').lower()
        for bad in ('hey guys', 'did you know', 'in this video', 'today we', 'hello friends', 'welcome back', 'namaste doston', 'aaj hum'):
            if bad in hook_txt: warn.append(f'hook uses banned filler opener "{bad}"; rewrite with immediate tension/curiosity')
    if r.get('watermark') in ('@your_handle', '@aapka_handle'): warn.append('watermark is still the placeholder')
    if end > quality_cfg["max_reel_seconds"]: warn.append(f'{end:.0f}s is long for a Reel')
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
    from zaroori import ffmpeg
    with open(spec, encoding='utf-8') as handle:
        r = json.load(handle)
    want = r['scenes'][-1]['t'][1]
    fail, warn = [], []
    if not os.path.exists(mp4): return ['no output file'], []
    p = subprocess.run([ffmpeg(), '-hide_banner', '-i', mp4, '-vf', 'blackdetect=d=0.3:pix_th=0.04,freezedetect=n=-60dB:d=1.5', '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True, errors='replace')
    log = p.stderr
    if p.returncode: return ['file does not decode'], []
    m = re.search(r'Duration: (\d+):(\d+):([\d.]+)', log)
    if m:
        dur = int(m[1])*3600+int(m[2])*60+float(m[3])
        if abs(dur-want) > quality_cfg["duration_tolerance_seconds"]: fail.append(f'duration {dur:.2f}s, planned {want}s')
    if not re.search(r'Video:.*\b1080x1920\b', log): fail.append('not 1080x1920')
    if 'Audio:' not in log: fail.append('no audio track')
    tail = log[log.rfind('Summary:'):]
    i = re.search(r'I:\s*(-?[\d.]+) LUFS', tail); pk = re.search(r'Peak:\s*(-?[\d.]+) dBFS', tail)
    target = audio_cfg["voice_lufs_target"] if r.get("audio") else audio_cfg["ambience_only_lufs_target"]
    if not i or not pk:
        fail.append("audio loudness or peak measurement unavailable")
    if i and abs(float(i[1])-target) > audio_cfg["lufs_tolerance"]: warn.append(f'loudness {i[1]} LUFS (target {target})')
    if pk and float(pk[1]) > audio_cfg["true_peak_max_dbfs"]: fail.append(f'true peak {pk[1]} dBFS may clip')
    for x in re.findall(r'black_start:([\d.]+)', log):
        if .5 < float(x) < want-.6: warn.append(f'black frames at {x}s')
    for x in re.findall(r'freeze_start: ([\d.]+)', log): warn.append(f'picture holds still from {x}s')
    print(f'measured: loudness {i[1] if i else "?"} LUFS, peak {pk[1] if pk else "?"} dBFS')
    return fail, warn
if __name__ == '__main__':
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("spec")
    ap.add_argument("video", nargs="?")
    ap.add_argument("--require-style-lock", action="store_true")
    args = ap.parse_args()
    fail, warn = measure(args.spec, args.video) if args.video else lint(args.spec, args.require_style_lock)
    for x in fail: print('FAIL', x)
    for x in warn: print('WARN', x)
    print(f'{"check" if args.video else "lint"}: {len(fail)} fail, {len(warn)} warn'); sys.exit(1 if fail else 0)
