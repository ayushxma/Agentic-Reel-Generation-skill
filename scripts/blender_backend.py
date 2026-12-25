#!/usr/bin/env python3
"""Host Python adapter for the optional Blender scene builder."""
import argparse
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

from cfg import ROOT, load_config, caption_y, watermark
from series import series_label

BUILDER = ROOT / "blender" / "scene_builder.py"

def executable():
    override = os.environ.get("BLENDER_BIN")
    if override:
        return shutil.which(override) or (override if Path(override).is_file() else None)
    found = shutil.which("blender")
    if found:
        return found
    mac = Path("/Applications/Blender.app/Contents/MacOS/Blender")
    return str(mac) if mac.is_file() else None

def scene_settings(spec, index):
    scene = spec["scenes"][index]
    custom = scene.get("blender", {})
    if not isinstance(custom, dict):
        raise ValueError("scene blender settings must be an object")
    desc = str(scene.get("drishya") or scene.get("jagah") or "").lower()
    world = spec.get("world")
    asset = "temple" if world == "mythology" else "room"
    if any(k in desc for k in ("forest", "jungle", "van", "ashram", "ped", "jhaadi")):
        asset = "forest"
    settings = {"asset": asset, "style": scene.get("style", spec.get("style", "pattachitra" if world == "mythology" else "neela")),
                "camera": scene.get("camera", "push"),
                "mood": "night" if world == "horror" else "warm",
                "seed": load_config("blender")["default_seed"] + index}
    # Existing camera names outside this backend use the default push.
    if settings["camera"] not in ("push", "orbit", "pan", "still"):
        settings["camera"] = "push"
    if isinstance(spec.get("palette"), list) and len(spec["palette"]) >= 5:
        settings["palette"] = spec["palette"]
    if spec.get("style_lock"):
        if "style" in custom and custom["style"] != spec.get("style"):
            raise ValueError("Blender style must match the approved reel style")
        if "palette" in custom and custom["palette"] != spec.get("palette"):
            raise ValueError("Blender palette must match the approved reel palette")
    settings.update(custom)
    return settings

def invoke(job, directory):
    binary = executable()
    if not binary:
        raise RuntimeError("Blender unavailable. Install Blender or set BLENDER_BIN.")
    cfg = load_config("blender")
    job = {"engine": cfg["engine"], "samples": cfg["samples"], **job}
    path = Path(directory) / "job.json"
    path.write_text(json.dumps(job, ensure_ascii=False), encoding="utf-8")
    result = subprocess.run([binary, "--background", "--factory-startup",
                             "--python-exit-code", "1", "--python", str(BUILDER),
                             "--", "--job", str(path)], capture_output=True, text=True)
    if result.returncode:
        raise RuntimeError("Blender render failed: " + (result.stderr + result.stdout)[-3000:])

def job_for(spec, index, width, height, fps, frames, **extra):
    return {"settings": scene_settings(spec, index), "width": width, "height": height,
            "fps": fps, "frames": max(1, frames), **extra}

class Composite:
    """Add the existing captions and watermark over Blender frames."""
    def __init__(self, spec_path, width=1080, height=1920):
        import caption as cap
        self.base = str(Path(spec_path).resolve().parent)
        self.r = json.loads(Path(spec_path).read_text(encoding="utf-8"))
        self.W, self.H = width, height
        self.fps = int(self.r.get("fps", 24))
        self.parts = [tuple(s["t"]) for s in self.r["scenes"]]
        self.dur = self.parts[-1][1]
        self.lines, self.caps = cap.taiyaar(self.r, self.base, width, height*caption_y(self.r),
                                           width*self.r.get("caption_size", .108 if self.r["world"] == "mythology" else .133),
                                           self.parts)
        self.cap = cap
        self.frame_dir = None
        self.first_frame = 0

    def frame(self, t):
        import cv2
        n = max(1, int(round(t*self.fps))-self.first_frame+1)
        path = Path(self.frame_dir) / ("frame_%06d.png" % n)
        img = cv2.imread(str(path))
        if img is None:
            raise RuntimeError("Missing Blender frame: " + str(path))
        if img.shape[:2] != (self.H, self.W):
            img = cv2.resize(img, (self.W, self.H))
        self.cap.draw_all(self.caps, img, t, self.lines)
        if watermark(self.r):
            self.cap.watermark(img, watermark(self.r), .35)
        if series_label(self.r):
            self.cap.watermark(img, series_label(self.r), .45, True)
        return img

    @property
    def ambience(self):
        return [["goonj", 0, self.dur, 1], ["hawa", 0, self.dur, 1]]

    def files(self, i):
        return []

def render(spec_path, output):
    from jodo import hissa, awaaz, _run, _resolve_audio_layers
    r = Composite(spec_path)
    out = Path(output).resolve()
    out.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="blender-reel-", dir=str(out.parent)) as tmp:
        tmp = Path(tmp)
        shots = []
        for i, (a, b) in enumerate(r.parts):
            f0, f1 = round(a*r.fps), round(b*r.fps)
            if f1 <= f0:
                raise ValueError("Scene must span at least one frame")
            folder = tmp / ("scene-%03d" % (i+1))
            folder.mkdir()
            invoke(job_for(r.r, i, r.W, r.H, r.fps, f1-f0, mode="animation",
                           frames_dir=str(folder)), folder)
            r.frame_dir, r.first_frame = folder, f0
            shot = tmp / ("shot-%03d.mp4" % (i+1))
            hissa(r, i, str(shot))
            shots.append(shot)
        listing = tmp / "concat.txt"
        listing.write_text("".join("file '%s'\n" % s.name for s in shots), encoding="utf-8")
        video = tmp / "video.mp4"
        _run(["-f", "concat", "-safe", "0", "-i", str(listing), "-c", "copy", str(video)])
        voice = os.path.join(r.base, r.r["audio"]) if r.r.get("audio") else None
        awaaz(str(video), str(out), r.dur, voice, _resolve_audio_layers(r.r, r.ambience, r.dur),
              r.r.get("awaaz_shuru", 0))

def still(spec_path, index, local_frame, image, blend=None, fraction=None, asset_only=False):
    spec = json.loads(Path(spec_path).read_text(encoding="utf-8"))
    cfg = load_config("blender")
    fps = int(spec.get("fps", 24))
    a, b = spec["scenes"][index]["t"]
    frames = max(1, round(b*fps)-round(a*fps))
    fraction = fraction if fraction is not None else cfg["preview_fraction"]
    if not 0 < fraction <= 1:
        raise ValueError("Preview fraction must be between 0 and 1")
    width, height = max(2, round(1080*fraction)), max(2, round(1920*fraction))
    image = Path(image).resolve() if image else None
    blend = Path(blend).resolve() if blend else None
    for p in (image, blend):
        if p:
            p.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="blender-asset-") as tmp:
        job = job_for(spec, index, width, height, fps, frames,
                      mode="asset" if asset_only else "still", frame=local_frame)
        if image:
            job["image"] = str(image)
        if blend:
            job["blend"] = str(blend)
        invoke(job, tmp)

def preview_sheet(spec_path, times=None):
    import cv2
    from jodo import sheet
    r = Composite(spec_path)
    times = times or [(a+b)/2 for a, b in r.parts]
    class Previews:
        def frame(self, t):
            idx = next((i for i, (a, b) in enumerate(r.parts) if a <= t < b), len(r.parts)-1)
            a, b = r.parts[idx]
            local = max(1, round(t*r.fps)-round(a*r.fps)+1)
            with tempfile.TemporaryDirectory(prefix="blender-preview-") as tmp:
                image = Path(tmp) / "frame.png"
                still(spec_path, idx, local, image)
                img = cv2.imread(str(image))
            if img is None:
                raise RuntimeError("Blender preview image missing")
            img = cv2.resize(img, (r.W, r.H))
            r.cap.draw_all(r.caps, img, t, r.lines)
            if watermark(r.r):
                r.cap.watermark(img, watermark(r.r), .35)
            if series_label(r.r):
                r.cap.watermark(img, series_label(r.r), .45, True)
            return img
    sheet(Previews(), times)

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    sub = ap.add_subparsers(dest="command", required=True)
    sub.add_parser("doctor")
    a = sub.add_parser("asset", help="Save editable Blender scene and optional preview")
    a.add_argument("spec")
    a.add_argument("--scene", type=int, default=1, help="One based scene number")
    a.add_argument("--blend", required=True)
    a.add_argument("--image")
    args = ap.parse_args()
    if args.command == "doctor":
        path = executable()
        print(path or "Blender not found; set BLENDER_BIN or install Blender.")
        return 0 if path else 1
    spec = json.loads(Path(args.spec).read_text(encoding="utf-8"))
    if not 1 <= args.scene <= len(spec["scenes"]):
        ap.error("--scene is outside the scene list")
    still(args.spec, args.scene-1, 1, args.image, args.blend, asset_only=not args.image)
    return 0

if __name__ == "__main__":
    try:
        sys.exit(main())
    except (ValueError, RuntimeError, OSError) as exc:
        raise SystemExit(str(exc))
