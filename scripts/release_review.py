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
