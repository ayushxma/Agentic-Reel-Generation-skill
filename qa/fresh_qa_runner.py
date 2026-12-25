#!/usr/bin/env python3
"""Build a minimal independent QA packet from final artifacts.

This script deliberately does not call an LLM or claim independent review.
Run it as a separate process/context and give the packet to a reviewer who did
not create the Reel. The reviewer returns qa/review-response.template.json.
"""
import argparse, hashlib, json, shutil
from pathlib import Path

def sha(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("video")
    ap.add_argument("--spec")
    ap.add_argument("--brief")
    ap.add_argument("--style-lock")
    ap.add_argument("--mechanical-report")
    ap.add_argument("--art-manifest", help="Asset provenance manifest from the render or reviewer")
    ap.add_argument("--out", default="qa/fresh-review-packet")
    args = ap.parse_args()
    video = Path(args.video).resolve()
    if not video.is_file():
        ap.error(f"video not found: {video}")
    out = Path(args.out)
    if args.spec and out.exists() and any((out / name).exists() for name in
            ("review-packet.json", "art", "art-manifest.json", "final.mp4")):
        ap.error("Choose a fresh output directory for each art review")
    out.mkdir(parents=True, exist_ok=True)
    copied = []
    sources = [("final.mp4", video), ("reel.json", Path(args.spec) if args.spec else None), ("brief.json", Path(args.brief) if args.brief else None),
               ("style-lock.json", Path(args.style_lock) if args.style_lock else None),
               ("mechanical-report.json", Path(args.mechanical_report) if args.mechanical_report else None)]
    for name, src in sources:
        if src is None:
            continue
        src = src.resolve()
        if not src.is_file():
            ap.error(f"artifact not found: {src}")
        dest = out / name
        if src != dest.resolve():
            shutil.copy2(src, dest)
        copied.append({"file": name, "sha256": sha(dest), "bytes": dest.stat().st_size})
    art = None
    if args.spec:
        from art_packet import build_art_packet
        try:
            build_art_packet(video, args.spec, out)
        except (ValueError, OSError) as exc:
            ap.error(str(exc))
        art = "art/manifest.json"
        provenance = Path(args.art_manifest) if args.art_manifest else Path(str(video) + ".art-manifest.json")
        if provenance.is_file():
            if provenance.resolve() != (out / "art-manifest.json").resolve():
                shutil.copy2(provenance, out / "art-manifest.json")
        elif args.art_manifest:
            ap.error(f"art manifest not found: {provenance}")
    packet = {
        "status": "NEEDS_HUMAN_REVIEW",
        "reviewer_instruction": "Review only the attached final artifacts. Do not rely on creator chat/history. Mark each gate PASS/FAIL/NOT_ASSESSABLE and cite concrete timestamps/evidence.",
        "artifacts": copied,
        "art_review_frames": art,
        "asset_manifest": "art-manifest.json" if art and (out / "art-manifest.json").is_file() else None,
        "gates": json.loads((Path(__file__).resolve().parent / "gates.json").read_text(encoding="utf-8"))["release_gates"],
        "response_template": "review-response.template.json"
    }
    (out / "review-packet.json").write_text(json.dumps(packet, indent=2) + "\n", encoding="utf-8")
    template = {
        "reviewer": "", "independent_of_creator": False,
        "gate_results": [{"id": g["id"], "status": "NOT_ASSESSABLE", "evidence": ""} for g in packet["gates"]],
        "pillar_scores": {name: None for name in ("Hook", "Script & Accuracy", "Human Voiceover", "Captions & Sync", "Visuals & Motion", "Audio Mix & BGM")},
        "overall": "NEEDS_HUMAN_REVIEW", "notes": ""
    }
    if art:
        from art_packet import ART_CRITERIA
        template["art_review"] = {
            "status": "NEEDS_HUMAN_REVIEW",
            "criteria": {name: {"score": None, "evidence": []} for name in ART_CRITERIA},
            "asset_provenance": ""
        }
    (out / "review-response.template.json").write_text(json.dumps(template, indent=2) + "\n", encoding="utf-8")
    print(f"QA packet created: {out.resolve()}")
    print("Status: NEEDS_HUMAN_REVIEW (no independent reviewer was invoked)")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
