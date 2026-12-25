import json
import os
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import qa


class ReelLintTests(unittest.TestCase):
    def write_spec(self, data):
        handle = tempfile.NamedTemporaryFile("w", suffix=".json", encoding="utf-8", delete=False)
        json.dump(data, handle, ensure_ascii=False)
        handle.close()
        self.addCleanup(lambda: os.path.exists(handle.name) and os.unlink(handle.name))
        return handle.name

    def test_rejects_missing_scenes(self):
        fail, _ = qa.lint(self.write_spec({"world": "horror", "scenes": []}))
        self.assertIn("no scenes", fail)

    def test_rejects_non_contiguous_scenes(self):
        spec = {
            "world": "horror",
            "silent_ok": True,
            "captions": [{"text": "A door moved", "t": 0.2}],
            "scenes": [
                {"t": [0, 3], "jagah": "room", "camera": "push"},
                {"t": [4, 7], "jagah": "hall", "camera": "pan"}
            ]
        }
        fail, _ = qa.lint(self.write_spec(spec))
        self.assertTrue(any("starts at" in item for item in fail))

    def test_accepts_contiguous_scene_timeline_without_hard_failures(self):
        spec = {
            "world": "horror",
            "silent_ok": True,
            "captions": [{"text": "The clock stopped", "t": 0.3}],
            "scenes": [
                {"t": [0, 3], "jagah": "room", "camera": "push", "cheez": ["clock"]},
                {"t": [3, 6], "jagah": "hall", "camera": "pan", "cheez": ["door"]}
            ]
        }
        fail, _ = qa.lint(self.write_spec(spec))
        self.assertEqual([], fail)

    def test_bundled_examples_are_valid_json_and_have_scenes(self):
        for relative in ("examples/horror.json", "examples/mythology.json"):
            with self.subTest(example=relative):
                data = json.loads((ROOT / relative).read_text(encoding="utf-8"))
                self.assertIn(data.get("world"), ("horror", "mythology"))
                self.assertTrue(data.get("scenes"))


if __name__ == "__main__":
    unittest.main()
