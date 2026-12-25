---
name: zlab-reel-base
description: Shared parent skill for ZLab 9:16 Instagram Reel renderers. Defines common safe zones, caption compositing, FFmpeg encoding, and voiceover/music ducking inherited by category skills.
---

# ZLab Reel Base (Parent Skill)

Do not invoke directly for final styling unless building a new category skill. Category skills inherit `ReelStyle` and `render_from_spec()` from `scripts/base_renderer.py`.

## Inherited Traits
- Output resolution: `1080x1920` (9:16), `30fps`, `yuv420p` H.264 + AAC.
- IG safe margins: captions stay clear of top/bottom UI overlays.
- Audio pipeline: optional `voiceover` + background `music` mixed with configurable music gain.
