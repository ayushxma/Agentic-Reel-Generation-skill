"""Write a record of bundled art sources used by a rendered reel."""
import json
from pathlib import Path
from cfg import ROOT

def write_manifest(spec, output, backend):
    catalog = json.loads((ROOT / "assets/polyhaven/manifest.json").read_text(encoding="utf-8"))["assets"]
    scenes = []
    for index, scene in enumerate(spec["scenes"]):
        roles = []
        if backend == "blender":
            from blender_backend import scene_settings
            cfg = scene_settings(spec, index)
            for prop in cfg.get("props", []):
                role = prop.get("type")
                if role in ("diya", "castle_door", "oil_lamp") and role not in roles:
                    roles.append(role)
            if cfg.get("asset_library", True):
                asset = cfg.get("asset")
                if asset == "temple":
                    roles.append("temple_stone")
                    if cfg.get("default_diyas", True):
                        roles.append("diya")
                elif asset == "room":
                    roles.extend(("aged_wall", "wood_floor"))
                if cfg.get("hdri", cfg.get("mood") == "night"):
                    roles.append("moonlight")
        scenes.append({"scene": index+1, "bundled_assets": [
            {"id": catalog[role]["id"], "page": catalog[role]["page"],
             "license": catalog[role]["license"], "authors": catalog[role]["authors"]}
            for role in dict.fromkeys(roles)]})
    data = {"backend": backend, "scenes": scenes,
            "note": "Bundled asset sources. Review any additional custom assets and their rights separately."}
    path = Path(str(output) + ".art-manifest.json")
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
