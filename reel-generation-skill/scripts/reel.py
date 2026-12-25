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
  reel.py history [--genre ...]           list previously published Reels to avoid repeats & reuse patterns"""
import json, os, subprocess, sys
D = os.path.dirname(os.path.abspath(__file__))
ENGINE = {'mythology': 'katha.py', 'horror': 'reel2d.py'}
def run(script, *args): return subprocess.run([sys.executable, os.path.join(D, script), *args]).returncode
def main(a):
    if not a: sys.exit(__doc__)
    cmd, rest = a[0], a[1:]
    if cmd == 'doctor': return run('zaroori.py')
    if cmd == 'voice': return run('tts.py', *rest)
    if cmd == 'time': return run('awaaz.py', *rest)
    if cmd == 'archive': return run('archive.py', 'save', *rest)
    if cmd == 'history': return run('archive.py', 'list', *rest)
    if cmd not in ('lint', 'sheet', 'stills', 'render', 'check') or not rest: sys.exit(__doc__)
    spec = rest[0]; world = json.load(open(spec, encoding='utf-8')).get('world')
    if world not in ENGINE: sys.exit('reel.json needs "world": "mythology" or "horror"')
    if cmd == 'lint': return run('qa.py', spec)
    if cmd == 'check': return run('qa.py', spec, rest[1])
    if cmd == 'sheet': return run(ENGINE[world], spec, '--sheet')
    if cmd == 'stills': return run(ENGINE[world], spec, '--dekho', rest[1])
    if len(rest) < 2: sys.exit(__doc__)
    return run('qa.py', spec) or run(ENGINE[world], spec, rest[1]) or run('qa.py', spec, rest[1])
if __name__ == '__main__': sys.exit(main(sys.argv[1:]))
