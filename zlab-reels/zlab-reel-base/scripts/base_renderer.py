#!/usr/bin/env python3
"""Shared base renderer inherited by all ZLab category Reel scripts."""

from __future__ import annotations

import argparse
import json
import subprocess
import tempfile
from dataclasses import dataclass, field
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

W, H = 1080, 1920


@dataclass(frozen=True)
class ReelStyle:
    category: str
    bg_rgba: tuple[int, int, int, int] = (16, 18, 22, 255)
    box_rgba: tuple[int, int, int, int] = (0, 0, 0, 180)
    text_rgba: tuple[int, int, int, int] = (245, 245, 245, 255)
    font_size: int = 58
    default_duration: float = 3.5
    vignette: bool = False
    grain: int = 0
    music_volume: float = 0.18
    extra_vf: tuple[str, ...] = field(default_factory=tuple)


def load_font(size: int) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    for candidate in (
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
        "/System/Library/Fonts/Supplemental/Arial Bold.ttf",
        "C:\\Windows\\Fonts\\arialbd.ttf",
    ):
        if Path(candidate).exists():
            return ImageFont.truetype(candidate, size=size)
    return ImageFont.load_default()


def wrap_text(draw: ImageDraw.ImageDraw, text: str, font, max_width: int) -> list[str]:
    words = text.split()
    lines, current = [], []
    for word in words:
        trial = " ".join(current + [word])
        if draw.textbbox((0, 0), trial, font=font)[2] <= max_width:
            current.append(word)
        else:
            if current:
                lines.append(" ".join(current))
            current = [word]
    if current:
        lines.append(" ".join(current))
    return lines


def build_caption_png(text: str, style: ReelStyle, out_path: Path) -> Path:
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    font = load_font(style.font_size)
    lines = wrap_text(draw, text, font, max_width=W - 180)

    line_h = style.font_size + 16
    box_h = len(lines) * line_h + 48
    y0 = H - 380 - box_h
    draw.rounded_rectangle([70, y0, W - 70, y0 + box_h], radius=24, fill=style.box_rgba)

    y = y0 + 24
    for line in lines:
        bbox = draw.textbbox((0, 0), line, font=font)
        x = (W - (bbox[2] - bbox[0])) // 2
        draw.text((x, y), line, font=font, fill=style.text_rgba)
        y += line_h

    img.save(out_path)
    return out_path


def render_segment(seg: dict, style: ReelStyle, index: int, workdir: Path) -> Path:
    duration = float(seg.get("duration", style.default_duration))
    media = Path(seg["media"])
    overlay = build_caption_png(seg["text"], style, workdir / f"cap_{index:03d}.png")
    out = workdir / f"seg_{index:03d}.mp4"

    vf = [
        f"scale={W}:{H}:force_original_aspect_ratio=increase",
        f"crop={W}:{H}",
        "fps=30",
        *style.extra_vf,
    ]
    if style.vignette:
        vf.append("vignette=PI/4")
    if style.grain > 0:
        vf.append(f"noise=alls={style.grain}:allf=t")

    is_image = media.suffix.lower() in {".png", ".jpg", ".jpeg", ".webp"}
    inp = ["-loop", "1", "-t", str(duration), "-i", str(media)] if is_image else [
        "-stream_loop", "-1", "-t", str(duration), "-i", str(media)
    ]
    cmd = [
        "ffmpeg", "-y", *inp, "-i", str(overlay),
        "-filter_complex", f"[0:v]{','.join(vf)}[bg];[bg][1:v]overlay=0:0[v]",
        "-map", "[v]", "-c:v", "libx264", "-pix_fmt", "yuv420p",
    ]
    if not is_image:
        cmd.append("-an")
    cmd.append(str(out))
    subprocess.run(cmd, check=True)
    return out


def render_from_spec(spec_path: Path, out_path: Path, style: ReelStyle) -> None:
    spec = json.loads(spec_path.read_text(encoding="utf-8"))
    out_path.parent.mkdir(parents=True, exist_ok=True)

    with tempfile.TemporaryDirectory() as tmp:
        workdir = Path(tmp)
        segments = [render_segment(s, style, i, workdir) for i, s in enumerate(spec["segments"])]
        concat_file = workdir / "concat.txt"
        concat_file.write_text("\n".join(f"file '{p}'" for p in segments), encoding="utf-8")

        merged = workdir / "merged.mp4"
        subprocess.run(
            ["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(concat_file), "-c", "copy", str(merged)],
            check=True,
        )

        voice = spec.get("voiceover")
        music = spec.get("music")
        if voice and music:
            subprocess.run([
                "ffmpeg", "-y", "-i", str(merged), "-i", voice, "-i", music,
                "-filter_complex",
                f"[2:a]volume={style.music_volume}[m];[1:a][m]amix=inputs=2:duration=first[a]",
                "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", str(out_path),
            ], check=True)
        elif voice:
            subprocess.run([
                "ffmpeg", "-y", "-i", str(merged), "-i", voice,
                "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-shortest", str(out_path),
            ], check=True)
        else:
            out_path.write_bytes(merged.read_bytes())


def category_cli(style: ReelStyle, description: str) -> None:
    parser = argparse.ArgumentParser(description=description)
    parser.add_argument("--spec", required=True, type=Path)
    parser.add_argument("--out", required=True, type=Path)
    args = parser.parse_args()
    render_from_spec(args.spec, args.out, style)
