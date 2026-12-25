# Art quality workflow

## Builder

Read the visual brief, style lock and scene timing. For Blender work, use the
selected upstream skills in `vendor/blender-skills/skills/`. The collection is
pinned in `vendor/blender-skills/SOURCE.md` and retains its MIT license.

- `blender-core` for the Python API and local runner
- `blender-environment-kits` and `blender-hardsurface-modeling` for sets and props
- `blender-pbr-materials` for material maps and surface scale
- `blender-stylized-npr` for illustrated treatments
- `blender-lighting-lookdev` and `blender-camera-framing` for composition
- `blender-animation` and `blender-rendering` for motion and output
- `blender-asset-qa` for mesh inspection

Use the smallest relevant set. The upstream files describe Blender 5.x
workflows. Check the installed version and available features before using a
specific tool. Run the upstream tools from their vendor root when their
examples use relative paths.

Build a shot plan with the focal subject, camera, light direction, material
scale, caption space and intended motion. Use the bundled CC0 library where it
fits. Stylized mythology needs deliberate motifs and palette choices. A
photographic texture alone does not reproduce a folk art style. Check cultural
references and character design with the approved brief.

Render a preview sheet with `reel.py sheet PLAN --backend blender`. Inspect the
actual images at phone size and at full size. Refine the weak shots. Use
`reel.py blender-assets` for editable scene exports. For a coherent mesh asset,
`reel.py blender-asset-qa FILE.blend --objects NAME --profile render` invokes
the upstream geometry review. Its findings require interpretation for intentional
open surfaces and separate parts.

## Inspector

Read `references/art-review-rubric.md`. Review in a fresh context using the
final video, sampled frames, style brief and asset manifest. Watch the full clip
for motion and transitions. Write timestamped observations for each criterion.
If the reviewer cannot view or hear the relevant material, leave it
NEEDS_HUMAN_REVIEW. Return defects to the Builder with the scene, timestamp,
observed problem and requested change. Review the new render after changes.

## Review packet

    python3 qa/fresh_qa_runner.py output/final.mp4 --spec work/reel.json --out qa/review-01

The CLI render writes `final.mp4.art-manifest.json` alongside the video.
The packet copies it and samples frames from each scene, up to 90 frames.
Use a fresh output directory. For a video rendered elsewhere, supply
`--art-manifest FILE` with the actual asset sources. The Inspector completes
`art_review` in the response template. Archiving requires passing art criteria,
timestamped evidence and asset provenance notes.

## Bundled assets

`assets/polyhaven/manifest.json` lists source pages, authors, licenses and files.
The CC0 library includes sandstone, damaged plaster, wood, moonlight HDRI,
a brass diya, a castle door and an oil lamp. The builder uses selected assets
for suitable presets. Scene props can also specify `diya`, `castle_door` or
`oil_lamp` with `location` and `height` in meters. Inspect their orientation
and scale in the preview. Set `use_asset_library` to false in
`config/blender.json` to disable automatic library use.

Blender is optional. The built in renderer remains available and has its own
illustrated assets. A fallback changes the look, so inspect the actual output.
The selected upstream skills retain their MIT notices. Poly Haven assets are
CC0. Other components retain their existing license terms.

The visual reference board is `assets/art-reference-board.jpg`. It contains
style previews and source texture swatches. The review packet includes a copy
when available. The Inspector must compare the relevant style and inspect the
actual rendered footage.

Example scene props

    "blender": {
      "asset": "room",
      "props": [
        {"type": "castle_door", "location": [0.45, 1.05, 0], "height": 3.0},
        {"type": "oil_lamp", "location": [-1, -2, 0], "height": 0.8}
      ]
    }

These props are placed in the scene alongside the procedural set. Inspect
placement before rendering. For a door replacement, remove or adjust the
procedural door in the scene builder to avoid overlapping geometry.
