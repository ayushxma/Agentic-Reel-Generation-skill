# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (c) 2026 Ayush Maurya
"""Run inside Blender with --python scene_builder.py -- --job job.json."""
import argparse
import json
import math
import random
import sys
from pathlib import Path

import bpy
from mathutils import Vector

PALETTES = {
    "pattachitra": ["#183d43", "#d38d35", "#a53526", "#f3ddaa", "#427960"],
    "neela": ["#11192d", "#344b75", "#797fa1", "#a5b8d2", "#47364d"],
    "laal": ["#271923", "#80332e", "#ba6040", "#e7a777", "#583443"],
    "kitaab": ["#274759", "#dfa656", "#d46952", "#f8e8be", "#629b8b"],
    "kathputli": ["#284b63", "#d88e30", "#be4745", "#ffdf97", "#54805c"],
}
ASSETS = ("temple", "forest", "room", "abstract")

def color(value):
    h = value.lstrip("#")
    if len(h) != 6:
        raise ValueError("Palette colors must be six digit hex values")
    rgb = [int(h[i:i+2], 16)/255 for i in (0, 2, 4)]
    return tuple(c/12.92 if c <= .04045 else ((c+.055)/1.055)**2.4 for c in rgb) + (1,)

def material(name, shade, texture="stone"):
    m = bpy.data.materials.new(name)
    m.diffuse_color = color(shade)
    m.use_nodes = True
    n, links = m.node_tree.nodes, m.node_tree.links
    bs = n.get("Principled BSDF")
    bs.inputs["Base Color"].default_value = color(shade)
    bs.inputs["Roughness"].default_value = .72
    if texture == "flat":
        return m
    noise = n.new("ShaderNodeTexNoise")
    noise.inputs["Scale"].default_value = 7 if texture == "stone" else 28
    noise.inputs["Detail"].default_value = 3
    ramp = n.new("ShaderNodeValToRGB")
    base = color(shade)
    ramp.color_ramp.elements[0].position = .18
    ramp.color_ramp.elements[0].color = tuple(c*.65 for c in base[:3]) + (1,)
    ramp.color_ramp.elements[1].position = .82
    ramp.color_ramp.elements[1].color = base
    links.new(noise.outputs["Fac"], ramp.inputs["Fac"])
    links.new(ramp.outputs["Color"], bs.inputs["Base Color"])
    bump = n.new("ShaderNodeBump")
    bump.inputs["Strength"].default_value = .22
    bump.inputs["Distance"].default_value = .055 if texture == "stone" else .018
    links.new(noise.outputs["Fac"], bump.inputs["Height"])
    links.new(bump.outputs["Normal"], bs.inputs["Normal"])
    if texture == "woven":
        wave = n.new("ShaderNodeTexWave")
        wave.wave_type = "BANDS"
        wave.inputs["Scale"].default_value = 45
        links.new(wave.outputs["Color"], bump.inputs["Height"])
    return m

def library_data():
    root = Path(__file__).resolve().parents[1]
    manifest = root / "assets" / "polyhaven" / "manifest.json"
    return root, json.loads(manifest.read_text(encoding="utf-8"))["assets"]

def library_material(role, tint):
    root, assets = library_data()
    files = assets[role]["files"]
    m = material("Poly Haven " + role, tint, "stone")
    nodes, links = m.node_tree.nodes, m.node_tree.links
    bs = nodes.get("Principled BSDF")
    previous = bs.inputs["Base Color"].links[0].from_socket
    uv = nodes.new("ShaderNodeTexCoord")
    mapping = nodes.new("ShaderNodeMapping")
    links.new(uv.outputs["UV"], mapping.inputs["Vector"])
    mapping.inputs["Scale"].default_value = (2, 2, 2)
    def image(key, noncolor=False):
        node = nodes.new("ShaderNodeTexImage")
        node.image = bpy.data.images.load(str(root / files[key]), check_existing=True)
        if noncolor:
            node.image.colorspace_settings.name = "Non-Color"
        links.new(mapping.outputs["Vector"], node.inputs["Vector"])
        return node
    albedo = image("base_color")
    mix = nodes.new("ShaderNodeMixRGB")
    mix.blend_type = "MULTIPLY"
    mix.inputs[0].default_value = .38
    links.new(previous, mix.inputs[1])
    links.new(albedo.outputs["Color"], mix.inputs[2])
    links.new(mix.outputs["Color"], bs.inputs["Base Color"])
    normal = nodes.new("ShaderNodeNormalMap")
    normal.inputs["Strength"].default_value = .3
    links.new(image("normal", True).outputs["Color"], normal.inputs["Color"])
    links.new(normal.outputs["Normal"], bs.inputs["Normal"])
    links.new(image("roughness", True).outputs["Color"], bs.inputs["Roughness"])
    return m

def library_model(role, location, height=1.0):
    root, assets = library_data()
    path = root / assets[role]["files"]["blend"]
    with bpy.data.libraries.load(str(path), link=False) as (source, dest):
        dest.objects = list(source.objects)
    objects = [o for o in dest.objects if o and o.type in {"MESH", "EMPTY", "CURVE"}]
    meshes = [o for o in objects if o.type in {"MESH", "CURVE"}]
    if not meshes:
        raise ValueError("Library model has no geometry: " + role)
    for obj in objects:
        bpy.context.collection.objects.link(obj)
    bpy.context.view_layer.update()
    points = [o.matrix_world @ Vector(c) for o in meshes for c in o.bound_box]
    low = Vector(tuple(min(p[i] for p in points) for i in range(3)))
    high = Vector(tuple(max(p[i] for p in points) for i in range(3)))
    scale = height / max(.001, high.z-low.z)
    root_obj = bpy.data.objects.new(role + " placement", None)
    bpy.context.collection.objects.link(root_obj)
    for obj in objects:
        if obj.parent is None:
            obj.parent = root_obj
    root_obj.scale = (scale, scale, scale)
    root_obj.location = (location[0]-(low.x+high.x)*.5*scale,
                         location[1]-(low.y+high.y)*.5*scale,
                         location[2]-low.z*scale)
    # Resolve the bundled maps if the source blend used relative paths.
    texture_dir = path.parent / "textures"
    for img in bpy.data.images:
        candidate = texture_dir / Path(bpy.path.basename(img.filepath)).name
        if candidate.is_file() and not img.packed_file:
            img.filepath = str(candidate)
            img.reload()
    return root_obj

def finish(obj, name, mat):
    obj.name = name
    obj.data.materials.append(mat)
    return obj

def box(name, loc, scale, mat, bevel=.06):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc)
    o = bpy.context.object
    o.scale = scale
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    finish(o, name, mat)
    if bevel:
        mod = o.modifiers.new("Soft edges", "BEVEL")
        mod.width = bevel
        mod.segments = 2
    return o

def cone(name, loc, bottom, top, depth, mat, vertices=16):
    bpy.ops.mesh.primitive_cone_add(vertices=vertices, radius1=bottom, radius2=top,
                                  depth=depth, location=loc)
    return finish(bpy.context.object, name, mat)

def orb(name, loc, scale, mat):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=16, ring_count=8, location=loc)
    o = bpy.context.object
    o.scale = scale
    return finish(o, name, mat)

def temple(m, rng):
    stone, gold, red, light, green = m
    box("Temple plinth", (0, 0, .22), (7, 5, .44), stone)
    for i in range(3):
        box("Front steps", (0, -2.7-i*.38, .16-i*.05), (4+i*.5, .5, .18), gold)
    for x in (-2.5, -1.3, 1.3, 2.5):
        cone("Carved pillar", (x, -1.25, 1.8), .26, .2, 2.8, stone)
        for z in (.58, 2.9, 3.17):
            cone("Pillar trim", (x, -1.25, z), .32, .32, .16, gold)
    box("Rear wall", (0, 1.4, 1.8), (5.8, .35, 3.2), stone)
    box("Lintel", (0, -1.25, 3.38), (6.1, .75, .4), red)
    for i in range(5):
        box("Tiered roof", (0, 0, 3.7+i*.32), (6-i*.83, 4.4-i*.63, .35),
            gold if i % 2 else red)
    cone("Roof finial", (0, 0, 5.45), .28, .04, .65, gold)

def forest(m, rng):
    bark, gold, red, light, leaves = m
    for i in range(22):
        x, y = rng.uniform(-5, 5), rng.uniform(-3, 5)
        if abs(x) < 1.35 and y < 2:
            continue
        h = rng.uniform(1.6, 3.6)
        cone("Tree trunk", (x, y, h/2), .15, .09, h, bark)
        for j in range(2):
            cone("Foliage canopy", (x, y, h+j*.7), 1.0-j*.22, .06,
                 1.8-j*.25, leaves, 9)
    for i in range(16):
        x, y = rng.uniform(-4, 4), rng.uniform(-3, 4)
        orb("Forest stone", (x, y, .14), (.28, .22, .18), bark)

def room(m, rng):
    wall, trim, red, light, dark = m
    box("Back wall", (0, 1.6, 2.1), (7, .25, 4.2), wall)
    box("Side wall", (-3.4, -.2, 2.1), (.25, 3.8, 4.2), wall)
    box("Door frame", (.45, 1.4, 1.6), (1.85, .2, 3.2), trim)
    box("Door", (.45, 1.25, 1.54), (1.55, .13, 3), dark)
    for z in (.75, 2.2):
        box("Door panel", (.45, 1.15, z), (1.15, .09, .95), wall)
    orb("Door handle", (1.02, 1.02, 1.45), (.09, .09, .09), trim)
    box("Window frame", (-2, 1.4, 2.45), (1.5, .22, 1.55), trim)
    box("Window pane", (-2, 1.25, 2.45), (1.25, .1, 1.3), light)
    box("Window mullion", (-2, 1.15, 2.45), (.07, .1, 1.35), trim)
    box("Window crossbar", (-2, 1.15, 2.45), (1.3, .1, .07), trim)

def abstract(m, rng):
    for i in range(18):
        x, y = rng.uniform(-3.5, 3.5), rng.uniform(-2.5, 3)
        h = rng.uniform(.5, 3.5)
        cone("Graphic column", (x, y, h/2), .35, .35, h, m[i % len(m)], 8)
        orb("Graphic cap", (x, y, h), (.4, .4, .4), m[(i+1) % len(m)])

def props(items, mats):
    if not isinstance(items, list):
        raise ValueError("Props must be a list")
    for item in items:
        kind = item.get("type")
        x, y, z = item.get("location", [0, 0, 0])
        if kind in ("diya", "castle_door", "oil_lamp"):
            library_model(kind, (x, y, z), float(item.get("height", 1.0)))
        elif kind == "lamp":
            cone("Lamp base", (x, y, z+.12), .36, .28, .24, mats[1])
            cone("Lamp stem", (x, y, z+.48), .10, .08, .65, mats[1])
            orb("Lamp glow", (x, y, z+.88), (.15, .15, .22), mats[3])
        elif kind == "figure":
            cone("Figure body", (x, y, z+.73), .30, .17, 1.0, mats[2])
            orb("Figure head", (x, y, z+1.42), (.22, .22, .25), mats[3])
            for dx in (-.27, .27):
                orb("Figure arm", (x+dx, y, z+.83), (.09, .10, .36), mats[2])
        elif kind == "stone":
            orb("Stone", (x, y, z+.20), (.42, .32, .25), mats[0])
        elif kind == "arch":
            for dx in (-.85, .85):
                box("Arch side", (x+dx, y, z+1.15), (.3, .5, 2.3), mats[1])
            box("Arch top", (x, y, z+2.35), (2.1, .5, .3), mats[2])
        else:
            raise ValueError("Unknown prop type: " + str(kind))

def aim(obj, target):
    obj.rotation_euler = (Vector(target)-obj.location).to_track_quat("-Z", "Y").to_euler()

def area(name, loc, target, power, shade, size):
    data = bpy.data.lights.new(name, "AREA")
    data.energy, data.shape, data.size = power, "DISK", size
    data.color = color(shade)[:3]
    obj = bpy.data.objects.new(name, data)
    bpy.context.collection.objects.link(obj)
    obj.location = loc
    aim(obj, target)

def build(job):
    bpy.ops.object.select_all(action="SELECT")
    bpy.ops.object.delete(use_global=False)
    scene = bpy.context.scene
    cfg = job.get("settings", {})
    asset = cfg.get("asset", "temple")
    if asset not in ASSETS:
        raise ValueError("Unknown asset: " + str(asset))
    style = cfg.get("style", "pattachitra")
    palette = cfg.get("palette") or PALETTES.get(style, PALETTES["neela"])
    if not isinstance(palette, list) or len(palette) < 5:
        raise ValueError("Blender palette needs at least five hex colors")
    texture = cfg.get("texture", "stone")
    if texture not in ("stone", "woven", "flat"):
        raise ValueError("Texture must be stone, woven or flat")
    mats = [material("Reel material %02d" % i, v, texture) for i, v in enumerate(palette[:5])]
    rng = random.Random(int(cfg.get("seed", 17)))
    box("Ground", (0, 0, -.18), (24, 24, .3), mats[0], .03)
    {"temple": temple, "forest": forest, "room": room, "abstract": abstract}[asset](mats, rng)
    if cfg.get("ornament", True):
        for x in range(-4, 5):
            for y in (-3.8, 3.8):
                tile = box("Border inlay", (x*.8, y, .015), (.28, .28, .035), mats[1], 0)
                tile.rotation_euler.z = math.pi/4
    if cfg.get("asset_library", True):
        role = "temple_stone" if asset == "temple" else "aged_wall" if asset == "room" else None
        names = {"Temple plinth", "Carved pillar", "Rear wall"} if asset == "temple" else {"Back wall", "Side wall"}
        if role:
            surface = library_material(role, palette[0])
            for obj in scene.objects:
                if obj.type == "MESH" and any(obj.name == n or obj.name.startswith(n + ".") for n in names):
                    obj.data.materials.clear()
                    obj.data.materials.append(surface)
        if asset == "room":
            floor_mat = library_material("wood_floor", palette[0])
            ground = bpy.data.objects.get("Ground")
            if ground:
                ground.data.materials.clear()
                ground.data.materials.append(floor_mat)
        if asset == "temple" and cfg.get("default_diyas", True):
            library_model("diya", (-2.2, -2.0, .44), .8)
            library_model("diya", (2.2, -2.0, .44), .8)
    props(cfg.get("props", []), mats)
    mood = cfg.get("mood", "night" if asset == "room" else "warm")
    if mood not in ("warm", "night", "neutral"):
        raise ValueError("Mood must be warm, night or neutral")
    key = {"warm": "#ffcf87", "night": "#8baeff", "neutral": "#ffffff"}[mood]
    area("Key", (2, -5, 8), (0, 0, 1.5), 950, key, 5)
    area("Rim", (-4, 3, 6), (0, 0, 1.5), 750, "#ffad69", 4)
    area("Fill", (4, 0, 4), (0, 0, 1), 300, "#b9d7ff", 4)
    if scene.world is None:
        scene.world = bpy.data.worlds.new("Reel world")
    scene.world.color = (.12, .12, .12)
    if cfg.get("asset_library", True) and cfg.get("hdri", mood == "night"):
        root, assets = library_data()
        scene.world.use_nodes = True
        nodes, links = scene.world.node_tree.nodes, scene.world.node_tree.links
        background = nodes.get("Background")
        env = nodes.new("ShaderNodeTexEnvironment")
        env.image = bpy.data.images.load(str(root / assets["moonlight"]["files"]["environment"]), check_existing=True)
        links.new(env.outputs["Color"], background.inputs["Color"])
        background.inputs["Strength"].default_value = .22
    camera_data = bpy.data.cameras.new("Reel camera")
    camera = bpy.data.objects.new("Reel camera", camera_data)
    bpy.context.collection.objects.link(camera)
    scene.camera = camera
    camera_data.lens = 38
    camera_data.sensor_fit = "VERTICAL"
    count = max(1, int(job["frames"]))
    scene.frame_start, scene.frame_end = 1, count
    motion = cfg.get("camera", "push")
    if motion not in ("push", "orbit", "pan", "still"):
        raise ValueError("Camera must be push, orbit, pan or still")
    positions = {
        "push": ((7, -13, 7), (5.8, -10.5, 6)),
        "orbit": ((8, -12, 7), ((2, -14, 7))),
        "pan": ((3, -13, 6), (8, -13, 6)),
        "still": ((6, -13, 7), (6, -13, 7)),
    }
    start, end = positions[motion]
    for frame, loc in ((1, start), (max(2, count), end)):
        camera.location = loc
        aim(camera, (0, 0, 1.9))
        camera.keyframe_insert(data_path="location", frame=frame)
        camera.keyframe_insert(data_path="rotation_euler", frame=frame)
    scene.frame_set(1)
    engine = job.get("engine", "EEVEE")
    if engine == "CYCLES":
        scene.render.engine = "CYCLES"
        scene.cycles.samples = int(job.get("samples", 32))
    else:
        try:
            scene.render.engine = "BLENDER_EEVEE_NEXT"
        except TypeError:
            scene.render.engine = "BLENDER_EEVEE"
    scene.render.resolution_x = int(job["width"])
    scene.render.resolution_y = int(job["height"])
    scene.render.resolution_percentage = 100
    scene.render.fps = int(job["fps"])
    scene.render.image_settings.file_format = "PNG"
    scene.render.film_transparent = False
    return scene

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--job", required=True)
    args = parser.parse_args(sys.argv[sys.argv.index("--")+1:])
    job = json.loads(Path(args.job).read_text(encoding="utf-8"))
    scene = build(job)
    if job.get("blend"):
        bpy.ops.file.pack_all()
        bpy.ops.wm.save_as_mainfile(filepath=job["blend"])
    mode = job["mode"]
    if mode == "animation":
        scene.render.filepath = str(Path(job["frames_dir"]) / "frame_######")
        bpy.ops.render.render(animation=True)
    elif mode == "still":
        scene.frame_set(max(1, min(scene.frame_end, int(job.get("frame", 1)))))
        scene.render.filepath = job["image"]
        bpy.ops.render.render(write_still=True)
    elif mode != "asset":
        raise ValueError("Unknown render mode")

if __name__ == "__main__":
    main()
