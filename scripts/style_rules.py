"""Shared style-lock checks for reel plans and render adapters."""
import json
import os
from cfg import load_config

def check_style_lock(spec, base, fail, required=False):
    cfg = load_config("style_lock")
    if not cfg["enabled"]:
        return
    lock_name = spec.get("style_lock")
    if not lock_name:
        if not required: return
        fail.append('style_lock is required; point to the approved lock JSON')
        return
    lock_path = os.path.join(base, lock_name)
    if not os.path.isfile(lock_path):
        fail.append('style lock file missing')
        return
    with open(lock_path, encoding="utf-8") as f:
        lock = json.load(f)
    requests = []
    request_path = os.path.join(base, spec.get("style_change_requests", "style-change-requests.jsonl"))
    if os.path.isfile(request_path):
        with open(request_path, encoding="utf-8") as f:
            requests = [json.loads(line) for line in f if line.strip()]
    for scene in spec.get("scenes", []):
        if "style" in cfg["locked_fields"] and "style" in scene and scene["style"] != spec.get("style"):
            fail.append("scene style differs from the approved reel style")
    for field in cfg["locked_fields"]:
        if field not in lock:
            fail.append(f"style lock missing {field}")
            continue
        values = [("reel", spec.get(field))]
        for i, scene in enumerate(spec.get("scenes", []), 1):
            overrides = scene.get("blender") or {}
            if isinstance(overrides, dict) and field in overrides:
                values.append((f"Blender scene {i}", overrides[field]))
        for source, value in values:
            if value == lock[field]:
                continue
            approved = any(q.get("status") == "approved" and q.get("field") == field
                           and q.get("old_value") == lock[field]
                           and q.get("new_value") == value
                           and q.get("approved_by") for q in requests)
            if not approved:
                fail.append(f"unapproved style change: {field} ({source})")

