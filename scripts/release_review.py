"""Validate a completed independent review before archiving a release."""
import json
import subprocess
import sys
from pathlib import Path
from cfg import load_config

PILLARS = ("Hook", "Script & Accuracy", "Human Voiceover", "Captions & Sync", "Visuals & Motion", "Audio Mix & BGM")

def validate(spec, packet_dir, response):
    packet_dir = Path(packet_dir).resolve()
    packet = json.loads((packet_dir / "review-packet.json").read_text(encoding="utf-8"))
    review = json.loads(Path(response).read_text(encoding="utf-8"))
    errors = []
    if json.loads(Path(spec).read_text(encoding="utf-8")) != json.loads((packet_dir / "reel.json").read_text(encoding="utf-8")):
        errors.append("review packet plan differs from archive plan")
    if not (packet_dir / "final.mp4").is_file():
        errors.append("review video missing")
    if not review.get("reviewer", "").strip() or review.get("independent_of_creator") is not True:
        errors.append("independent reviewer identification required")
    if review.get("overall") != "PASS":
        errors.append("review overall must be PASS")
    results = review.get("gate_results", [])
    expected = {g["id"] for g in packet["gates"]}
    if len(results) != len(expected) or {g.get("id") for g in results} != expected:
        errors.append("review must cover every gate once")
    for g in results:
        if g.get("status") != "PASS" or not str(g.get("evidence", "")).strip():
            errors.append(f"gate lacks passing evidence: {g.get('id')}")
    minimum = load_config("quality")["minimum_editorial_pillar_score"]
    for name in PILLARS:
        score = review.get("pillar_scores", {}).get(name)
        if type(score) not in (int, float) or not minimum <= score <= 10:
            errors.append(f"{name} needs a score from {minimum} to 10")
    art_path = packet_dir / "art" / "manifest.json"
    if packet.get("art_review_frames") != "art/manifest.json" or not art_path.is_file():
        errors.append("art review frames are required")
    elif not (packet_dir / "art-manifest.json").is_file():
        errors.append("asset provenance manifest is required")
    else:
        art_frames = json.loads(art_path.read_text(encoding="utf-8"))
        art_review = review.get("art_review") or {}
        if art_review.get("status") != "PASS":
            errors.append("art review must pass")
        if not str(art_review.get("asset_provenance") or "").strip():
            errors.append("asset provenance review evidence required")
        for name in ("composition", "lighting", "materials", "style_continuity", "motion", "caption_clearance"):
            item = (art_review.get("criteria") or {}).get(name) or {}
            score = item.get("score")
            if type(score) not in (int, float) or not minimum <= score <= 10:
                errors.append(f"art {name} needs a score from {minimum} to 10")
            evidence = item.get("evidence") or []
            if not evidence or not all(isinstance(e, dict) and
                    type(e.get("time_s")) in (int, float) and
                    0 <= e["time_s"] < art_frames["duration_s"] and
                    isinstance(e.get("note"), str) and e["note"].strip() for e in evidence):
                errors.append(f"art {name} needs timestamped visual evidence")
    if errors:
        raise ValueError("; ".join(errors))
    cli = Path(__file__).with_name("reel.py")
    subprocess.run([sys.executable, str(cli), "lint", str(spec)], check=True)
    qa = Path(__file__).with_name("qa.py")
    subprocess.run([sys.executable, str(qa), str(spec), str(packet_dir / "final.mp4")], check=True)
    return review

def record_win(root, title, review, notes):
    import datetime
    path = Path(root) / "memory" / "wins-log.md"
    entry = {"date": datetime.date.today().isoformat(), "title": title,
             "pillar_scores": review["pillar_scores"], "reviewer": review["reviewer"],
             "gate_evidence": review["gate_results"], "lesson": notes or review.get("notes", "")}
    with path.open("a", encoding="utf-8") as f:
        f.write("\n\n```json\n" + json.dumps(entry, ensure_ascii=False, indent=2) + "\n```\n")
