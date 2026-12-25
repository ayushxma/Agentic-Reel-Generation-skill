"""zaroori.py: jo cheezein chahiye wo hain ya nahi, dekhta hai. Jo nahi hain unhe khud install karta hai.
Seedhe chalane par:  python3 zaroori.py   sab ki haalat batata hai."""
import importlib, os, shutil, subprocess, sys
def _pip(*p):
    for extra in (['--break-system-packages'], []):
        if subprocess.run([sys.executable, '-m', 'pip', 'install', '-q', *extra, *p], capture_output=True).returncode == 0: importlib.invalidate_caches(); return True
    return False
def _mod(name, *pkgs):
    try: return importlib.import_module(name)
    except Exception:
        for p in pkgs:
            if _pip(p):
                try: return importlib.import_module(name)
                except Exception: pass
        raise SystemExit(f'"{pkgs[0]}" install nahi ho paya. Claude ki settings mein network ya "package managers" ki ijaazat dekhein, phir dobara chalayein.')
np = _mod('numpy', 'numpy'); cv2 = _mod('cv2', 'opencv-python-headless', 'opencv-python'); PIL = _mod('PIL', 'pillow')
def cairo():
    for n in ('cairocffi', 'cairo'):
        try: return importlib.import_module(n)
        except Exception: pass
    for n, p in (('cairocffi', 'cairocffi'), ('cairo', 'pycairo')):
        if _pip(p):
            try: return importlib.import_module(n)
            except Exception: pass
    raise SystemExit('cairo nahi mila. "pip install pycairo" chalakar dobara koshish karein.')
_ff = None
def ffmpeg():
    global _ff
    if _ff is None: _ff = shutil.which('ffmpeg') or _mod('imageio_ffmpeg', 'imageio-ffmpeg').get_ffmpeg_exe()
    return _ff
if __name__ == '__main__':
    from PIL import features
    print('numpy', np.__version__, '| opencv', cv2.__version__, '| pillow', PIL.__version__); print('cairo:', cairo().__name__); print('ffmpeg:', ffmpeg()); print('Hindi likhai:', 'seedhe Pillow se' if features.check('raqm') else 'harfbuzz se'); print('cpu:', os.cpu_count()); print('Sab taiyaar hai.')
