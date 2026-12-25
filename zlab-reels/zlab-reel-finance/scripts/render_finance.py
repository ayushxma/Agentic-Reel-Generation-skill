#!/usr/bin/env python3
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "zlab-reel-base" / "scripts"))
from base_renderer import ReelStyle, category_cli

STYLE = ReelStyle(
    category="finance",
    box_rgba=(6, 78, 59, 190),
    text_rgba=(236, 253, 245, 255),
    font_size=60,
    default_duration=3.4,
    vignette=False,
    grain=0,
    music_volume=0.15,
    extra_vf=("eq=saturation=1.02:contrast=1.08",),
)

if __name__ == "__main__":
    category_cli(STYLE, "Render a ZLab finance Reel")
