import json, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def test_config_thresholds_are_centralized_and_consistent():
    audio = json.loads((ROOT / "config/audio.json").read_text())
    quality = json.loads((ROOT / "config/quality.json").read_text())
    assert audio["true_peak_max_dbfs"] == -1.5
    assert audio["max_attempts"] == 3
    assert quality["fresh_qa_required_for_release"] is True

def test_agent_contracts_exist():
    agents = list((ROOT / "agents").glob("*.md"))
    assert len(agents) >= 1
    assert all("upstream_sha256" in p.read_text() and "must_not_do" in p.read_text() for p in agents)

def test_fresh_qa_runner_never_claims_pass_without_reviewer(tmp_path):
    video = tmp_path / "dummy.mp4"
    video.write_bytes(b"fixture-not-a-real-video")
    out = tmp_path / "packet"
    subprocess.run([sys.executable, str(ROOT / "qa/fresh_qa_runner.py"), str(video), "--out", str(out)], check=True, capture_output=True, text=True)
    packet = json.loads((out / "review-packet.json").read_text())
    assert packet["status"] == "NEEDS_HUMAN_REVIEW"

def test_story_lint_warns_for_missing_architecture(tmp_path):
    plan = tmp_path / "reel.json"
    plan.write_text(json.dumps({"scenes": []}))
    proc = subprocess.run([sys.executable, str(ROOT / "scripts/reel_lint_v3.py"), str(plan)], capture_output=True, text=True)
    assert proc.returncode == 0
    assert "missing open_loop" in proc.stdout
