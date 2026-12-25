#!/usr/bin/env python3
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "zlab-reel-base" / "scripts"))
from base_renderer import ReelStyle, category_cli

STYLE = ReelStyle(
    category="history",
    box_rgba=(28, 22, 16, 185),
    text_rgba=(244, 233, 212, 255),
    font_size=56,
    default_duration=4.5,
    vignette=True,
    grain=12,
    music_volume=0.18,
    extra_vf=("eq=saturation=0.75:contrast=1.08",),
)

if __name__ == "__main__":
    category_cli(STYLE, "Render a ZLab history Reel")
