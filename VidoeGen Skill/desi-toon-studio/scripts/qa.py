#!/usr/bin/env python3
"""Automated QA gate. Exit 1 on failure. Also writes a contact sheet for visual review."""
import argparse, json, re, subprocess, sys

p = argparse.ArgumentParser(); p.add_argument("video"); p.add_argument("--script", required=True)
p.add_argument("--voice", required=True); p.add_argument("--sheet", default="qa_sheet.jpg")
a = p.parse_args()
probe = lambda f: json.loads(subprocess.check_output(["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", f]))
info = probe(a.video); v = next(s for s in info["streams"] if s["codec_type"] == "video")
dur = float(info["format"]["duration"]); log = subprocess.run(
    ["ffmpeg", "-hide_banner", "-i", a.video, "-vf", "blackdetect=d=0.5,freezedetect=d=3", "-af", "ebur128=peak=true", "-f", "null", "-"],
    capture_output=True, text=True).stderr
lufs = re.findall(r"I:\s+(-?[\d.]+) LUFS", log); peak = re.findall(r"Peak:\s+(-?[\d.]+) dBFS", log)
lines = [l.strip() for l in open(a.script, encoding="utf-8") if l.strip() and not l.startswith("[PART")]
checks = {
    "size": (v["width"], v["height"]) in [(1080, 1920), (1920, 1080), (1080, 1080), (1080, 1350)],
    "has_audio": any(s["codec_type"] == "audio" for s in info["streams"]),
    "duration_matches_voice": abs(dur - float(probe(a.voice)["format"]["duration"])) < .3,
    "no_black": "black_start" not in log,
    "no_freeze": "freeze_start" not in log,
    "loudness": bool(lufs) and -17 <= float(lufs[-1]) <= -12,
    "true_peak": bool(peak) and float(peak[-1]) <= -0.5,
    "line_length": all(len(l.split()) <= 10 for l in lines),
}
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", a.video, "-vf", f"fps=6/{dur},scale=360:-1,tile=3x2",
                "-frames:v", "1", a.sheet], check=True)
print(json.dumps(dict(passed=all(checks.values()), checks=checks, lufs=lufs[-1:] , sheet=a.sheet), indent=1))
sys.exit(0 if all(checks.values()) else 1)
