"""Dependency doctor. Checks by default; installs only with explicit --install opt-in.

Use a virtual environment before installing:
  python3 -m venv .venv
  . .venv/bin/activate
  python3 scripts/zaroori.py --install
"""
import importlib, os, shutil, subprocess, sys

ALLOW_INSTALL = "--install" in sys.argv[1:] or os.environ.get("REEL_AUTO_INSTALL") == "1"

def _pip(*packages):
    if not ALLOW_INSTALL:
        return False
    cmd = [sys.executable, "-m", "pip", "install", "-q", *packages]
    result = subprocess.run(cmd, capture_output=True, text=True)
    if result.returncode == 0:
        importlib.invalidate_caches()
        return True
    return False

def _mod(name, *packages):
    try:
        return importlib.import_module(name)
    except Exception:
        for package in packages:
            if _pip(package):
                try:
                    return importlib.import_module(name)
                except Exception:
                    pass
        hint = " Re-run with --install from an activated virtual environment to opt in." if not ALLOW_INSTALL else ""
        raise SystemExit(f'Missing dependency "{packages[0]}".{hint}')

np = _mod("numpy", "numpy")
cv2 = _mod("cv2", "opencv-python-headless")
PIL = _mod("PIL", "pillow")

def cairo():
    for name in ("cairocffi", "cairo"):
        try:
            return importlib.import_module(name)
        except Exception:
            pass
    for name, package in (("cairocffi", "cairocffi"), ("cairo", "pycairo")):
        if _pip(package):
            try:
                return importlib.import_module(name)
            except Exception:
                pass
    raise SystemExit('Missing Cairo binding. Install cairocffi in the active virtual environment.')

_ff = None
def ffmpeg():
    global _ff
    if _ff is None:
        _ff = shutil.which("ffmpeg")
        if _ff is None:
            try:
                _ff = _mod("imageio_ffmpeg", "imageio-ffmpeg").get_ffmpeg_exe()
            except SystemExit:
                raise SystemExit("FFmpeg was not found. Install FFmpeg or imageio-ffmpeg.")
    return _ff

if __name__ == "__main__":
    from PIL import features
    print("numpy", np.__version__, "| opencv", cv2.__version__, "| pillow", PIL.__version__)
    print("cairo:", cairo().__name__)
    print("ffmpeg:", ffmpeg())
    print("Hindi shaping:", "RAQM available" if features.check("raqm") else "RAQM unavailable; inspect Devanagari shaping manually")
    print("cpu:", os.cpu_count())
    print("Dependency check complete.")
