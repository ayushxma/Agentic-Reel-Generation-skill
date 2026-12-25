"""Read packaged policy settings. Paths are independent of the working directory."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def load_config(name):
    with (ROOT / "config" / (name + ".json")).open(encoding="utf-8") as f:
        return json.load(f)

def caption_y(spec):
    cfg = load_config("safe_zone")["caption_y"]
    genre = spec.get("genre") or spec.get("world") or "default"
    return spec.get("caption_y", cfg.get(genre, cfg["default"]))

def watermark(spec):
    return spec.get("watermark", load_config("branding")["default_watermark"])
