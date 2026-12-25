#!/usr/bin/env python3
"""TTS with edge-tts (online Microsoft service) and/or word timing with faster-whisper.
  speak: voice.py speak --text spoken.txt --voice hi-IN-SwaraNeural --out voice.mp3
  align: voice.py align --audio voice.mp3 --out words.json"""
import argparse, asyncio, json, re

def speak(a):
    import edge_tts
    text = "\n".join(l for l in open(a.text, encoding="utf-8").read().splitlines() if not l.strip().startswith("[PART"))
    asyncio.run(edge_tts.Communicate(re.sub(r"[*^]", "", text), a.voice, rate=a.rate).save(a.out))

def align(a):
    from faster_whisper import WhisperModel
    segs, _ = WhisperModel(a.model, compute_type="int8").transcribe(a.audio, word_timestamps=True)
    words = [dict(w=w.word.strip(), start=w.start, end=w.end) for s in segs for w in s.words]
    json.dump(words, open(a.out, "w", encoding="utf-8"), ensure_ascii=False)

p = argparse.ArgumentParser(); sub = p.add_subparsers(required=True)
s = sub.add_parser("speak"); s.add_argument("--text", required=True); s.add_argument("--voice", default="hi-IN-MadhurNeural")
s.add_argument("--rate", default="-5%"); s.add_argument("--out", default="voice.mp3"); s.set_defaults(f=speak)
s = sub.add_parser("align"); s.add_argument("--audio", required=True); s.add_argument("--model", default="small")
s.add_argument("--out", default="words.json"); s.set_defaults(f=align)
a = p.parse_args(); a.f(a)
