#!/usr/bin/env python3
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "zlab-reel-base" / "scripts"))
from base_renderer import ReelStyle, category_cli

STYLE = ReelStyle(
    category="science",
    box_rgba=(8, 47, 73, 190),
    text_rgba=(224, 242, 254, 255),
    font_size=58,
    default_duration=3.6,
    vignette=False,
    grain=0,
    music_volume=0.14,
    extra_vf=("eq=saturation=1.05:contrast=1.1",),
)

if __name__ == "__main__":
    category_cli(STYLE, "Render a ZLab science Reel")
