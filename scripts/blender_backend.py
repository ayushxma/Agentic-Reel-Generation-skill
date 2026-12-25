#!/usr/bin/env python3
"""Host Python adapter for the optional Blender scene builder."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

from cfg import ROOT, load_config, caption_y, watermark
from series import series_label
from style_rules import check_style_lock

BUILDER = ROOT / "blender" / "scene_builder.py"

def executable():
    override = os.environ.get("BLENDER_BIN")
    if override:
        return shutil.which(override) or (override if Path(override).is_file() else None)
    found = shutil.which("blender")
    if found:
        return found
    mac = Path("/Applications/Blender.app/Contents/MacOS/Blender")
    if mac.is_file():
        return str(mac)
    if sys.platform == "win32":
        roots = [Path(os.environ.get("ProgramFiles", r"C:\Program Files")),
                 Path(os.environ.get("LOCALAPPDATA", str(Path.home()))) / "Programs"]
        candidates = []
        for root in roots:
            candidates.extend((root / "Blender Foundation").glob("Blender*/blender.exe"))
        if candidates:
            return str(sorted(candidates, key=lambda p: p.stat().st_mtime, reverse=True)[0])
    return None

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
    settings["asset_library"] = load_config("blender").get("use_asset_library", True)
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
    log = Path(directory) / "blender.log"
    with log.open("w", encoding="utf-8") as stream:
        result = subprocess.run([binary, "--background", "--factory-startup",
                                 "--python-exit-code", "1", "--python", str(BUILDER),
                                 "--", "--job", str(path)], stdout=stream, stderr=subprocess.STDOUT)
    if result.returncode:
        with log.open("rb") as stream:
            stream.seek(0, os.SEEK_END)
            stream.seek(max(0, stream.tell() - 3000))
            detail = stream.read().decode("utf-8", errors="replace")
        raise RuntimeError("Blender render failed: " + detail)

def job_for(spec, index, width, height, fps, frames, base=None, **extra):
    errors = []
    if spec.get("style_lock"):
        if base is None:
            raise ValueError("Plan directory required for style validation")
        check_style_lock(spec, str(base), errors)
    if errors:
        raise ValueError("; ".join(errors))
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
        key = str(self.r.get("genre") or self.r.get("world") or "").lower()
        if key == "horror":
            return [["goonj", 0, self.dur, 1], ["hawa", 0, self.dur, 1]]
        # Other genres use their selected background score without a horror bed.
        return []

    def files(self, i):
        return []

def cache_fingerprint(reel, binary):
    """Conservatively invalidate shots when the plan or rendering inputs change."""
    digest = hashlib.sha256()
    digest.update(json.dumps(reel.r, sort_keys=True, ensure_ascii=False).encode("utf-8"))
    digest.update(json.dumps([reel.W, reel.H, reel.fps], sort_keys=True).encode())
    binary = Path(binary).resolve()
    info = binary.stat()
    digest.update(str((binary, info.st_size, info.st_mtime_ns)).encode())
    inputs = list((ROOT / "scripts").glob("*.py"))
    inputs += list((ROOT / "config").glob("*.json"))
    inputs += list((ROOT / "scripts" / "fonts").glob("*"))
    inputs += [BUILDER]
    inputs += [p for p in (ROOT / "assets" / "polyhaven").rglob("*") if p.is_file()]
    if reel.r.get("timing"):
        inputs.append(Path(reel.base) / reel.r["timing"])
    for path in sorted(set(inputs), key=str):
        if path.is_file():
            digest.update(str(path).encode())
            with path.open("rb") as f:
                for chunk in iter(lambda: f.read(1024 * 1024), b""):
                    digest.update(chunk)
    return digest.hexdigest()

def render(spec_path, output):
    from jodo import hissa, awaaz, _run, _resolve_audio_layers
    binary = executable()
    if not binary:
        raise RuntimeError("Blender unavailable. Install Blender or set BLENDER_BIN.")
    r = Composite(spec_path)
    out = Path(output).resolve()
    out.parent.mkdir(parents=True, exist_ok=True)
    cache = out.parent / (out.name + ".blender-cache")
    cache.mkdir(parents=True, exist_ok=True)
    fingerprint = cache_fingerprint(r, binary)
    shots = []
    for i, (a, b) in enumerate(r.parts):
        f0, f1 = round(a*r.fps), round(b*r.fps)
        if f1 <= f0:
            raise ValueError("Scene must span at least one frame")
        key = hashlib.sha256((fingerprint + ":" + str(i)).encode()).hexdigest()[:24]
        shot = cache / ("shot-%03d-%s.mp4" % (i+1, key))
        if shot.is_file() and shot.stat().st_size > 0:
            print("Reusing cached shot", i+1, flush=True)
            shots.append(shot)
            continue
        print("Rendering Blender shot", i+1, flush=True)
        with tempfile.TemporaryDirectory(prefix="shot-work-", dir=str(cache)) as tmp:
            folder = Path(tmp)
            invoke(job_for(r.r, i, r.W, r.H, r.fps, f1-f0, base=r.base,
                           mode="animation", frames_dir=str(folder)), folder)
            r.frame_dir, r.first_frame = folder, f0
            completed = folder / "encoded.mp4"
            hissa(r, i, str(completed))
            os.replace(completed, shot)
        shots.append(shot)
    with tempfile.TemporaryDirectory(prefix="blender-merge-", dir=str(out.parent)) as tmp:
        tmp = Path(tmp)
        listing = tmp / "concat.txt"
        # Shot names are generated locally and live together in the cache.
        listing.write_text("".join("file '%s'\n" % s.as_posix().replace("'", "'\\''") for s in shots), encoding="utf-8")
        video = tmp / "video.mp4"
        _run(["-f", "concat", "-safe", "0", "-i", str(listing), "-c", "copy", str(video)])
        voice = os.path.join(r.base, r.r["audio"]) if r.r.get("audio") else None
        final = tmp / "final.mp4"
        awaaz(str(video), str(final), r.dur, voice, _resolve_audio_layers(r.r, r.ambience, r.dur),
              r.r.get("awaaz_shuru", 0))
        os.replace(final, out)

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
        job = job_for(spec, index, width, height, fps, frames, base=Path(spec_path).resolve().parent,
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
    inspect = sub.add_parser("inspect", help="Inspect a coherent asset in a blend file")
    inspect.add_argument("blend")
    inspect.add_argument("--objects", nargs="+", required=True)
    inspect.add_argument("--profile", choices=("render", "game", "print"), default="render")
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
    if args.command == "inspect":
        binary = executable()
        if not binary:
            ap.error("Blender is required for mesh inspection")
        runner = ROOT / "vendor/blender-skills/skills/blender-core/scripts/run_in_blender.py"
        env = os.environ.copy()
        env["BLENDER_EXE"] = binary
        return subprocess.run([sys.executable, str(runner), "--blend", str(Path(args.blend).resolve()),
                               "--tool", "qa_check", "--require-pass", "--", "--objects",
                               *args.objects, "--profile", args.profile], env=env).returncode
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
