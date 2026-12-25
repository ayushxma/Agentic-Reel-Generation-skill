#!/usr/bin/env python3
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "zlab-reel-base" / "scripts"))
from base_renderer import ReelStyle, category_cli

STYLE = ReelStyle(
    category="horror",
    box_rgba=(0, 0, 0, 185),
    text_rgba=(235, 226, 220, 255),
    font_size=58,
    default_duration=2.8,
    vignette=True,
    grain=18,
    music_volume=0.22,
    extra_vf=("eq=saturation=0.55:contrast=1.15",),
)

if __name__ == "__main__":
    category_cli(STYLE, "Render a ZLab horror Reel")
