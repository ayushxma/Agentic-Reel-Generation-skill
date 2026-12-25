#!/usr/bin/env python3
"""One entry point for both visual worlds. reel.json needs "world": "mythology" or "horror".

  reel.py doctor                          install and verify dependencies
  reel.py voice lines.txt voice.mp3       generate voiceover MP3 (ElevenLabs/edge-tts/gTTS)
  reel.py time  voice.mp3 lines.txt timing.json
  reel.py lint  reel.json                 check the plan before drawing anything
  reel.py sheet reel.json                 one still per scene -> dekho.jpg
  reel.py stills reel.json 0.5,4,8        large stills at those seconds -> dekho.jpg
  reel.py render reel.json reel.mp4       lint, render (with voiceover + BGM), then check MP4
  reel.py check reel.json reel.mp4        check a finished MP4
  reel.py archive reel.json --title ...   gzip-compress & save an accepted Reel to memory/published_archive/
  reel.py blender-doctor                 locate optional Blender executable
  reel.py blender-assets reel.json --blend scene.blend [--image preview.png]
  reel.py render reel.json reel.mp4 --backend blender
  reel.py series init ID --title "Title"  initialize an approved series
  reel.py history [--series ID | --oneshot] [--genre ...]           list previously published Reels to avoid repeats & reuse patterns"""
import json, os, subprocess, sys
D = os.path.dirname(os.path.abspath(__file__))
ENGINE = {'mythology': 'katha.py', 'horror': 'reel2d.py'}
def run(script, *args): return subprocess.run([sys.executable, os.path.join(D, script), *args]).returncode
def main(a):
    if not a: sys.exit(__doc__)
    cmd, rest = a[0], a[1:]
    if cmd == 'doctor': return run('zaroori.py', *rest)
    if cmd == 'blender-doctor': return run('blender_backend.py', 'doctor', *rest)
    if cmd == 'blender-assets': return run('blender_backend.py', 'asset', *rest)
    if cmd == 'blender-asset-qa': return run('blender_backend.py', 'inspect', *rest)
    if cmd == 'voice': return run('tts.py', *rest)
    if cmd == 'time': return run('awaaz.py', *rest)
    if cmd == 'archive': return run('archive.py', 'save', *rest)
    if cmd == 'history': return run('archive.py', 'list', *rest)
    if cmd == 'series': return run('series.py', *rest)
    if cmd not in ('lint', 'sheet', 'stills', 'render', 'check') or not rest: sys.exit(__doc__)
    from cfg import load_config
    backend = None
    if '--backend' in rest:
        pos = rest.index('--backend')
        if pos+1 >= len(rest): sys.exit('--backend needs legacy, blender or auto')
        backend = rest[pos+1]
        del rest[pos:pos+2]
    legacy = '--legacy' in rest
    rest = [x for x in rest if x != '--legacy']
    if not rest: sys.exit(__doc__)
    spec = rest[0]; world = json.load(open(spec, encoding='utf-8')).get('world')
    if world not in ENGINE: sys.exit('reel.json needs "world": "mythology" or "horror"')
    spec_data = json.load(open(spec, encoding='utf-8'))
    backend = backend or spec_data.get('render_backend') or load_config('blender')['default_backend']
    if backend not in ('legacy', 'blender', 'auto'): sys.exit('Unknown render backend: '+str(backend))
    requested = backend
    if backend in ('auto', 'blender'):
        from blender_backend import executable
        if executable():
            backend = 'blender'
        else:
            print('Blender unavailable. Using the built-in renderer.', file=sys.stderr)
            backend = 'legacy'
    if cmd in ('lint', 'render'):
        status = run('reel_lint_v3.py', spec, *([] if legacy else ['--strict']))
        if status: return status
    if cmd == 'lint': return run('qa.py', spec, *([] if legacy else ['--require-style-lock']))
    if cmd == 'check':
        if len(rest) < 2: sys.exit(__doc__)
        return run('qa.py', spec, rest[1])
    if cmd in ('sheet', 'stills') and backend == 'blender':
        from style_rules import check_style_lock
        errors = []
        check_style_lock(spec_data, os.path.dirname(os.path.abspath(spec)), errors)
        if errors: sys.exit('; '.join(errors))
        from blender_backend import preview_sheet
        times = None
        if cmd == 'stills':
            if len(rest) < 2: sys.exit(__doc__)
            times = [float(t) for t in rest[1].split(',')]
        try:
            preview_sheet(spec, times)
            return 0
        except (RuntimeError, OSError) as exc:
            if requested != 'auto':
                print(str(exc), file=sys.stderr)
                return 1
            print('Blender preview failed; using built-in renderer: '+str(exc), file=sys.stderr)
            backend = 'legacy' 
    if cmd == 'sheet': return run(ENGINE[world], spec, '--sheet')
    if cmd == 'stills': return run(ENGINE[world], spec, '--dekho', rest[1])
    if len(rest) < 2: sys.exit(__doc__)
    status = run('qa.py', spec, *([] if legacy else ['--require-style-lock']))
    if status: return status
    if backend == 'blender':
        from blender_backend import render
        try:
            render(spec, rest[1])
        except (RuntimeError, OSError) as exc:
            if requested != 'auto':
                print(str(exc), file=sys.stderr)
                return 1
            print('Blender render failed; using built-in renderer: '+str(exc), file=sys.stderr)
            backend = 'legacy'
        except ValueError as exc:
            print(str(exc), file=sys.stderr)
            return 1
    if backend == 'legacy':
        status = run(ENGINE[world], spec, rest[1])
        if status: return status
    status = run('qa.py', spec, rest[1])
    if status: return status
    from art_manifest import write_manifest
    write_manifest(spec_data, rest[1], backend)
    return 0
if __name__ == '__main__': sys.exit(main(sys.argv[1:]))
