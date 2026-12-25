#!/usr/bin/env python3
"""archive.py: Compress and store accepted/published Reel data inside the skill's
memory/published_archive/ folder so future generations learn winning patterns
and never repeat already-published topics.

Commands:
  python3 archive.py save reel.json --title "Title" --genre horror [--lines lines.txt] [--timing timing.json] [--hook-formula "..."] [--notes "..."]
  python3 archive.py list [--genre horror|mythology|learning|cartoon|custom]
"""
import argparse, datetime, gzip, hashlib, json, os, re, sys, subprocess
from series import identity, valid_id, load_bible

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
    sid, part = identity(spec)
    if args.series and args.series != sid:
        raise ValueError("--series must match series_id in the reel plan")
    if sid:
        load_bible(sid)
        if any(r.get("series_id") == sid and r.get("part_number") == part
               for r in _load_index().get("reels", [])):
            raise ValueError("This series part is already archived")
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
        "series_id": sid,
        "part_number": part,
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
        "analytics": {
            "views": args.views,
            "avg_watch_s": args.avg_watch_s,
            "completion_pct": args.completion_pct,
            "shares": args.shares,
            "saves": args.saves,
            "comments": args.comments,
            "experiment": args.experiment or "",
        },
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
        "series_id": sid,
        "part_number": part,
        "style": spec.get("style") or spec.get("maahaul"),
        "hook_formula": args.hook_formula or "",
        "duration_s": duration_s,
        "scene_count": len(scenes),
        "word_count": word_count,
        "bgm": spec.get("bgm", "auto"),
        "caption_y": spec.get("caption_y"),
        "caption_size": spec.get("caption_size"),
        "notes": args.notes or "",
        "analytics": {
            "views": args.views,
            "avg_watch_s": args.avg_watch_s,
            "completion_pct": args.completion_pct,
            "shares": args.shares,
            "saves": args.saves,
            "comments": args.comments,
            "experiment": args.experiment or "",
        },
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
    if args.series:
        if not valid_id(args.series):
            raise ValueError("Invalid series ID")
        reels = [r for r in reels if r.get("series_id") == args.series]
    if args.series:
        reels = sorted(reels, key=lambda r: r.get("part_number") or 0)
    if args.oneshot:
        reels = [r for r in reels if not r.get("series_id")]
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
            f"| series={r.get('series_id') or 'standalone'} part={r.get('part_number') or '-'} "
            f"| bgm={r.get('bgm')} | hook={r.get('hook_formula') or 'n/a'} "
            f"| views={(r.get('analytics') or {}).get('views') or 'n/a'} "
            f"| completion={(r.get('analytics') or {}).get('completion_pct') or 'n/a'}% "
            f"| {r['archive_file']}"
        )


def main():
    p = argparse.ArgumentParser(description="Manage compressed published Reel archive inside the skill")
    sub = p.add_subparsers(dest="cmd", required=True)

    ps = sub.add_parser("save", help="Gzip-compress and store an accepted/published Reel")
    ps.add_argument("reel_json", help="Path to accepted reel.json")
    ps.add_argument("--series", help="Series ID, must match the reel plan")
    ps.add_argument("--title", required=True, help="Reel title or topic label")
    ps.add_argument("--genre", default=None, choices=["horror", "mythology", "learning", "cartoon", "mystery", "comedy", "emotional", "custom"])
    ps.add_argument("--review-packet", required=True, help="Directory with final.mp4, reel.json and review-packet.json")
    ps.add_argument("--review-response", required=True, help="Completed independent review JSON")
    ps.add_argument("--lines", default=None, help="Path to lines.txt")
    ps.add_argument("--timing", default=None, help="Path to timing.json")
    ps.add_argument("--lang", default=None, help="hi | hinglish | en")
    ps.add_argument("--hook-formula", default=None, help="Hook formula used (e.g. prohibition, contradiction)")
    ps.add_argument("--notes", default=None, help="What worked well / user feedback")
    ps.add_argument("--views", type=int, default=None, help="Authorized IG/YT view count")
    ps.add_argument("--avg-watch-s", type=float, default=None, help="Average watch time in seconds")
    ps.add_argument("--completion-pct", type=float, default=None, help="Completion rate percentage")
    ps.add_argument("--shares", type=int, default=None, help="Shares count")
    ps.add_argument("--saves", type=int, default=None, help="Saves count")
    ps.add_argument("--comments", type=int, default=None, help="Comments count")
    ps.add_argument("--experiment", default=None, help="Variable tested (e.g. hook=prohibition)")
    ps.set_defaults(func=save_record)

    pl = sub.add_parser("list", help="List archived published Reels")
    pl.add_argument("--genre", default=None, choices=["horror", "mythology", "learning", "cartoon", "mystery", "comedy", "emotional", "custom"])
    group = pl.add_mutually_exclusive_group()
    group.add_argument("--series", help="List episodes from one series")
    group.add_argument("--oneshot", action="store_true", help="List standalone reels")
    pl.set_defaults(func=list_records)

    args = p.parse_args()
    if args.cmd == "save":
        from release_review import validate, record_win
        try:
            spec = json.load(open(args.reel_json, encoding="utf-8"))
            sid, _ = identity(spec)
            if args.series and args.series != sid:
                raise ValueError("--series must match series_id in the reel plan")
            if sid:
                load_bible(sid)
            review = validate(args.reel_json, args.review_packet, args.review_response)
        except (ValueError, OSError, KeyError, subprocess.CalledProcessError) as exc:
            p.error(f"release review incomplete: {exc}")
        try:
            args.func(args)
        except (ValueError, OSError) as exc:
            p.error(str(exc))
        record_win(SKILL_ROOT, args.title, review, args.notes)
    else:
        try:
            args.func(args)
        except ValueError as exc:
            p.error(str(exc))


if __name__ == "__main__":
    main()
