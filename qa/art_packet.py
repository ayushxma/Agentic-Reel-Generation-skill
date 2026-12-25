"""Extract review frames and contact sheets from the actual final video."""
import json
from pathlib import Path

ART_CRITERIA = ("composition", "lighting", "materials", "style_continuity",
                "motion", "caption_clearance")

def build_art_packet(video, spec_path, out, max_frames=90):
    import cv2
    from PIL import Image, ImageDraw
    out = Path(out)
    frames_dir = out / "art" / "frames"
    frames_dir.mkdir(parents=True, exist_ok=True)
    spec = json.loads(Path(spec_path).read_text(encoding="utf-8"))
    cap = cv2.VideoCapture(str(video))
    try:
        fps = cap.get(cv2.CAP_PROP_FPS)
        count = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
        if fps <= 0 or count <= 0:
            raise ValueError("Cannot read video frame rate or duration for art review")
        duration = count / fps
        candidates = []
        for i, scene in enumerate(spec.get("scenes", []), 1):
            a, b = scene["t"]
            margin = min(.2, max(0, b-a)*.15)
            candidates.extend((i, t) for t in (a+margin, (a+b)/2, b-margin))
        if not candidates:
            raise ValueError("No scenes available for art review")
        total_candidates = len(candidates)
        if len(candidates) > max_frames:
            candidates = [candidates[round(i*(len(candidates)-1)/(max_frames-1))]
                          for i in range(max_frames)]
        records, seen = [], set()
        for scene, time_s in candidates:
            index = max(0, min(count-1, round(time_s*fps)))
            if index in seen:
                continue
            seen.add(index)
            cap.set(cv2.CAP_PROP_POS_FRAMES, index)
            ok, frame = cap.read()
            if not ok or frame is None:
                raise ValueError(f"Cannot decode review frame {index}")
            h, w = frame.shape[:2]
            if w > 720:
                frame = cv2.resize(frame, (720, round(h*720/w)), interpolation=cv2.INTER_AREA)
            rel = Path("art") / "frames" / ("frame-%03d.jpg" % (len(records)+1))
            if not cv2.imwrite(str(out / rel), frame, [cv2.IMWRITE_JPEG_QUALITY, 90]):
                raise OSError("Cannot write review frame")
            records.append({"scene": scene, "time_s": round(index/fps, 3), "file": str(rel)})
    finally:
        cap.release()
    import shutil
    board = Path(__file__).resolve().parents[1] / "assets" / "art-reference-board.jpg"
    if board.is_file():
        shutil.copy2(board, out / "art" / "reference-board.jpg")
    sheets = []
    for offset in range(0, len(records), 12):
        group = records[offset:offset+12]
        canvas = Image.new("RGB", (1080, 1524), "#202020")
        draw = ImageDraw.Draw(canvas)
        for j, rec in enumerate(group):
            x, y = (j % 4)*270, (j // 4)*508
            with Image.open(out / rec["file"]) as im:
                thumb = im.convert("RGB")
                thumb.thumbnail((270, 480))
                canvas.paste(thumb, (x+(270-thumb.width)//2, y))
            draw.text((x+6, y+482), f"Scene {rec['scene']}  {rec['time_s']:.2f}s", fill="white")
        name = f"art/sheet-{offset//12+1:02d}.jpg"
        canvas.save(out / name, quality=90)
        sheets.append(name)
    manifest = {"duration_s": duration, "fps": fps, "frames": records, "sheets": sheets,
                "candidate_count": total_candidates, "sampled_count": len(records),
                "note": "Samples support review. Watch the full video for motion and continuity."}
    (out / "art" / "manifest.json").write_text(json.dumps(manifest, indent=2)+"\n", encoding="utf-8")
    return manifest
