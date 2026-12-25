#!/usr/bin/env python3
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "zlab-reel-base" / "scripts"))
from base_renderer import ReelStyle, category_cli

STYLE = ReelStyle(
    category="life-lessons",
    box_rgba=(15, 23, 42, 190),
    text_rgba=(248, 250, 252, 255),
    font_size=62,
    default_duration=4.0,
    vignette=False,
    grain=4,
    music_volume=0.16,
    extra_vf=("eq=saturation=1.08:contrast=1.05",),
)

if __name__ == "__main__":
    category_cli(STYLE, "Render a ZLab life-lessons Reel")
