---
name: reel-blender-art
description: Create editable procedural Blender scenes, materials, textures, lighting and camera motion for Reel Generation Skill. Use when the parent reel workflow selects the Blender backend or asks for Blender assets.
metadata:
  author: Ayush Maurya
  version: "3.5"
---

# Blender art workflow

Read `../references/blender-workflow.md` and
`../references/art-quality-workflow.md`. Select relevant skills from
`../vendor/blender-skills/skills/` for modeling, materials, lighting and QA.

1. Read the reel plan and approved style lock. Choose an asset for each shot.
2. Set the scene's `blender` options for the desired asset, camera, mood,
   texture and props. Preserve the approved style and palette.
3. Export an editable scene with `reel.py blender-assets` or inspect a sheet
   with `reel.py sheet --backend blender`.
4. Inspect framing, style, caption space and lighting. Adjust the scene settings
   until they match the story. The generated assets are stylized prototypes.
5. Render with `reel.py render --backend blender`. The parent workflow adds
   captions, watermark and audio and runs mechanical quality checks.

Use the legacy backend for shots that need the existing hand drawn visuals.
Do not promise a full character animation or a specific folk painting style
from the procedural presets. Save and edit the .blend scene when bespoke art
is needed.

## Quality review

Use the bundled Poly Haven library where it matches the approved look.
Inspect previews against the brief. The independent Inspector follows
`../references/art-review-rubric.md` and records timestamped evidence.
