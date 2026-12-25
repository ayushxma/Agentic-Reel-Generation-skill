#!/usr/bin/env python3
"""archive.py: Compress and store accepted/published Reel data inside the skill's
memory/published_archive/ folder so future generations learn winning patterns
and never repeat already-published topics.

Commands:
  python3 archive.py save reel.json --title "Title" --genre horror [--lines lines.txt] [--timing timing.json] [--hook-formula "..."] [--notes "..."]
  python3 archive.py list [--genre horror|mythology|learning|cartoon|custom]
"""
import argparse, datetime, gzip, hashlib, json, os, re, sys

SKILL_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ARCHIVE_DIR = os.path.join(SKILL_ROOT, "memory", "published_archive")
RECORDS_DIR = os.path.join(ARCHIVE_DIR, "records")
INDEX_PATH = os.path.join(ARCHIVE_DIR, "index.json")


def _ensure_dirs():
    os.makedirs(RECORDS_DIR, exist_ok=True)
    if not os.path.exists(INDEX_PATH):
        with open(INDEX_PATH, "w", encoding="utf-8") as f:
            json.dump({"version": 1, "total_published": 0, "reels": []}, f, ensure_ascii=False, indent=2)


def _slugify(text):
    s = re.sub(r"[^a-zA-Z0-9]+", "-", text.strip().lower()).strip("-")
    return s[:48] or "reel"


def _load_index():
    _ensure_dirs()
    with open(INDEX_PATH, "r", encoding="utf-8") as f:
        return json.load(f)


def _save_index(idx):
    idx["total_published"] = len(idx.get("reels", []))
    with open(INDEX_PATH, "w", encoding="utf-8") as f:
        json.dump(idx, f, ensure_ascii=False, indent=2)


def save_record(args):
    _ensure_dirs()
    spec = json.load(open(args.reel_json, "r", encoding="utf-8"))
    lines_text = ""
    if args.lines and os.path.exists(args.lines):
        lines_text = open(args.lines, "r", encoding="utf-8").read().strip()
    timing_data = None
    if args.timing and os.path.exists(args.timing):
        timing_data = json.load(open(args.timing, "r", encoding="utf-8"))

    today = datetime.date.today().isoformat()
    slug = _slugify(args.title)
    h = hashlib.sha1(json.dumps(spec, sort_keys=True, ensure_ascii=False).encode("utf-8")).hexdigest()[:6]
    rec_id = f"{today}_{slug}_{h}"
    gz_name = f"{rec_id}.json.gz"
    gz_path = os.path.join(RECORDS_DIR, gz_name)

    scenes = spec.get("scenes") or []
    duration_s = round(float(scenes[-1]["t"][1]), 2) if scenes and "t" in scenes[-1] else 0.0
    word_count = len(lines_text.split()) if lines_text else sum(len(c.get("text", "").split()) for c in spec.get("captions", []))
    genre = (args.genre or spec.get("genre") or spec.get("world") or "custom").lower()

    payload = {
        "id": rec_id,
        "date": today,
        "title": args.title,
        "genre": genre,
        "world": spec.get("world"),
        "style": spec.get("style") or spec.get("maahaul"),
        "hook_formula": args.hook_formula or "",
        "language": args.lang or "",
        "duration_s": duration_s,
        "scene_count": len(scenes),
        "word_count": word_count,
        "bgm": spec.get("bgm", "auto"),
        "bgm_level": spec.get("bgm_level", 0.85),
        "caption_y": spec.get("caption_y"),
        "caption_size": spec.get("caption_size"),
        "notes": args.notes or "",
        "analytics": None,  # optional slot: populated only when an analytics API/skill is connected
        "reel_json": spec,
        "lines_txt": lines_text,
        "timing_summary": {
            "duration": timing_data.get("duration") if timing_data else None,
            "andaza": timing_data.get("andaza") if timing_data else None,
            "line_count": len(timing_data.get("lines", [])) if timing_data else len(lines_text.splitlines()),
        },
    }

    raw_bytes = json.dumps(payload, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
    with gzip.open(gz_path, "wb", compresslevel=9) as gz:
        gz.write(raw_bytes)
    comp_bytes = os.path.getsize(gz_path)

    idx = _load_index()
    idx["reels"].append({
        "id": rec_id,
        "date": today,
        "title": args.title,
        "genre": genre,
        "world": spec.get("world"),
        "style": spec.get("style") or spec.get("maahaul"),
        "hook_formula": args.hook_formula or "",
        "duration_s": duration_s,
        "scene_count": len(scenes),
        "word_count": word_count,
        "bgm": spec.get("bgm", "auto"),
        "caption_y": spec.get("caption_y"),
        "caption_size": spec.get("caption_size"),
        "notes": args.notes or "",
        "analytics": None,  # optional slot: populated only when an analytics API/skill is connected
        "archive_file": f"records/{gz_name}",
        "raw_bytes": len(raw_bytes),
        "compressed_bytes": comp_bytes,
    })
    _save_index(idx)
    ratio = (1 - comp_bytes / max(len(raw_bytes), 1)) * 100
    print(f"archived: {rec_id} ({len(raw_bytes)}B -> {comp_bytes}B gzip, {ratio:.1f}% smaller)")


def list_records(args):
    idx = _load_index()
    reels = idx.get("reels", [])
    if args.genre:
        reels = [r for r in reels if r.get("genre") == args.genre.lower()]
    if not reels:
        print("No published reels archived yet.")
        return
    print(f"Published archive ({len(reels)} reel(s)):")
    for r in reels:
        print(
            f"- [{r['date']}] {r['title']} | genre={r['genre']} | style={r.get('style')} "
            f"| {r['duration_s']}s ({r['scene_count']} scenes, {r['word_count']} words) "
            f"| bgm={r.get('bgm')} | hook={r.get('hook_formula') or 'n/a'} "
            f"| {r['archive_file']}"
        )


def main():
    p = argparse.ArgumentParser(description="Manage compressed published Reel archive inside the skill")
    sub = p.add_subparsers(dest="cmd", required=True)

    ps = sub.add_parser("save", help="Gzip-compress and store an accepted/published Reel")
    ps.add_argument("reel_json", help="Path to accepted reel.json")
    ps.add_argument("--title", required=True, help="Reel title or topic label")
    ps.add_argument("--genre", default=None, choices=["horror", "mythology", "learning", "cartoon", "mystery", "comedy", "emotional", "custom"])
    ps.add_argument("--lines", default=None, help="Path to lines.txt")
    ps.add_argument("--timing", default=None, help="Path to timing.json")
    ps.add_argument("--lang", default=None, help="hi | hinglish | en")
    ps.add_argument("--hook-formula", default=None, help="Hook formula used (e.g. prohibition, contradiction)")
    ps.add_argument("--notes", default=None, help="What worked well / user feedback")
    ps.set_defaults(func=save_record)

    pl = sub.add_parser("list", help="List archived published Reels")
    pl.add_argument("--genre", default=None, choices=["horror", "mythology", "learning", "cartoon", "mystery", "comedy", "emotional", "custom"])
    pl.set_defaults(func=list_records)

    args = p.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
