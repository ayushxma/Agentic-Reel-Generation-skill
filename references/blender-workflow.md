# Blender workflow

The optional backend creates stylized 3D dioramas with procedural materials,
lighting, ornaments, camera motion and simple props. It uses Blender's Python
API and saves editable .blend scenes on request. The default `auto` backend uses Blender when available and the built-in renderer otherwise. Blender is installed separately from https://www.blender.org/.

## Select a backend

Run from the skill directory.

    python3 scripts/reel.py blender-doctor
    python3 scripts/reel.py sheet work/reel.json --backend blender
    python3 scripts/reel.py stills work/reel.json 0.5,3,7 --backend blender
    python3 scripts/reel.py render work/reel.json output/final.mp4 --backend blender

The `--backend` option accepts `legacy`, `blender` and `auto`. Auto selects
Blender when its executable is found and otherwise uses the legacy renderer.
In auto mode, Blender process failures fall back to the built-in renderer with a message. Explicit Blender rendering reports process failures. Set `render_backend` in the plan
to select a backend for subsequent commands. Use `BLENDER_BIN` to specify
the executable if it is outside the usual paths.

## Export editable art

    python3 scripts/reel.py blender-assets work/reel.json --scene 1 --blend work/scene.blend --image work/preview.png

The scene number starts at 1. The exported image is a low resolution art
preview without caption overlays. The sheet command includes captions.
The .blend file contains the generated geometry, materials, lights and camera.
Changes made in Blender stay in that file. To reproduce the result through the
CLI, update the reel settings or extend the scene builder.

## Scene options

Add a `blender` object to any scene in the reel JSON. The following fragment
shows the supported values.

```json
{
  "blender": {
    "asset": "temple",
    "style": "pattachitra",
    "texture": "woven",
    "mood": "warm",
    "camera": "push",
    "ornament": true,
    "seed": 17,
    "props": [
      {"type": "lamp", "location": [-1, -2, 0]},
      {"type": "figure", "location": [1, -3, 0]}
    ]
  }
}
```

Assets are `temple`, `forest`, `room` and `abstract`. Props are `lamp`,
`figure`, `stone` and `arch`. Locations use Blender coordinates in meters.
Textures are `stone`, `woven` and `flat`. Moods are `warm`, `night` and
`neutral`. Cameras are `push`, `orbit`, `pan` and `still`. The style
selects a palette preset. An explicit palette can contain five hex colors.
When a style lock is present, Blender style and palette settings must match
the approved plan.

`config/blender.json` controls the engine, Cycles sample count, preview
fraction and default seed. Use `EEVEE` for the default renderer or `CYCLES`
for Cycles. Full renders write temporary PNG frames for each shot and can
require substantial disk space and time.

## Production notes

Scene selection uses simple defaults and a few scene description keywords.
Set explicit assets and props for story specific shots. The built in figures
are simple shapes and the style presets provide color and decoration. They
do not reproduce the full range of the legacy folk art illustrations. Inspect
previews for composition, continuity and caption contrast before rendering.

The existing caption, voice, audio and release review workflow applies to
both backends. Blender does not generate dialogue or music.

Blender is GPL software. Blender's license permits commercial use of artwork
created with it. The new Blender Python scene builder carries its own GPL
notice. Third party assets retain their individual terms. See
`blender/LICENSE.md`, `THIRD_PARTY_NOTICE.txt` and the
[Blender licensing guidance](https://www.blender.org/about/license/).


## Resume and platform support

Completed shots are cached in `<output-name>.blender-cache/`. Reuse depends
on the plan, timing, code, configuration, Blender executable and output size.
Temporary frames are removed after each shot. Cached shots remain available
after an interrupted render. Remove the cache folder to reclaim disk space.

Executable discovery checks `BLENDER_BIN`, PATH, the standard macOS app
location and common Windows Blender folders. Blender is optional. The built-in
renderer remains available on machines without it.

Horror uses the wind and drone bed by default. Other genres use their selected
background music without that bed. Set `ambience` in the plan to override
these defaults.
