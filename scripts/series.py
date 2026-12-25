#!/usr/bin/env python3
"""Manage the continuity bible for one named reel series."""
import argparse
import json
from pathlib import Path
import re
from cfg import ROOT

SERIES_ROOT = ROOT / "memory" / "series"
TEMPLATE = SERIES_ROOT / "series_bible.template.json"

def valid_id(value):
    return isinstance(value, str) and bool(re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", value))

def bible_path(series_id):
    if not valid_id(series_id):
        raise ValueError("series_id must contain lowercase letters, digits and hyphens")
    return SERIES_ROOT / series_id / "series_bible.json"

def identity(spec):
    sid = spec.get("series_id")
    part = spec.get("part_number")
    label = spec.get("label")
    if label is not None and not isinstance(label, str):
        raise ValueError("label must be text")
    if sid is None or sid == "":
        if part is not None or spec.get("label"):
            raise ValueError("part_number and label require a series_id")
        return None, None
    if not valid_id(sid):
        raise ValueError("series_id must contain lowercase letters, digits and hyphens")
    if type(part) is not int or part < 1:
        raise ValueError("series reels require a positive integer part_number")
    if "label" in spec and spec["label"] is not None and not isinstance(spec["label"], str):
        raise ValueError("label must be text")
    return sid, part

def load_bible(series_id):
    path = bible_path(series_id)
    if not path.is_file():
        raise ValueError(f"Series bible missing: {path}. Initialize it after the user approves the series.")
    data = json.loads(path.read_text(encoding="utf-8"))
    if data.get("series_id") != series_id:
        raise ValueError("Series bible ID does not match its folder")
    return data

def series_label(spec):
    sid, part = identity(spec)
    if not sid:
        return None
    return spec.get("label") or f"Part {part}"

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    sub = ap.add_subparsers(dest="command", required=True)
    init = sub.add_parser("init")
    init.add_argument("series_id")
    init.add_argument("--title", required=True)
    show = sub.add_parser("show")
    show.add_argument("series_id")
    args = ap.parse_args()
    try:
        path = bible_path(args.series_id)
        if args.command == "show":
            print(json.dumps(load_bible(args.series_id), ensure_ascii=False, indent=2))
        else:
            if path.exists():
                raise ValueError("Series bible already exists")
            data = json.loads(TEMPLATE.read_text(encoding="utf-8"))
            data.update(series_id=args.series_id, title=args.title)
            path.parent.mkdir(parents=True, exist_ok=True)
            with path.open("x", encoding="utf-8") as f:
                json.dump(data, f, ensure_ascii=False, indent=2)
                f.write("\n")
            print(path)
    except (ValueError, OSError) as exc:
        ap.error(str(exc))

if __name__ == "__main__":
    main()
