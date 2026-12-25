# Published Reel Archive (Compressed Memory)

This directory stores **gzip-compressed snapshots** (`.json.gz`, level 9) of every finished Reel that the user **accepts or publishes**.

## Structure

- `index.json` — Lightweight, human-readable catalog of every accepted Reel (title, genre, world, style/mood, hook formula, duration, word count, BGM, caption settings, and pointer to its `.json.gz` file).
- `records/<date>_<slug>_<hash>.json.gz` — Compressed full snapshot (`reel.json`, `lines.txt`, timing summary, audio/BGM config, and feedback notes).

## How Agents Must Use This Folder

1. **Before scripting a new Reel:** Run `python3 S/reel.py history` (or read `index.json`) to:
   - Avoid repeating topics, characters, twists, or titles you already published.
   - Learn proven winning patterns (hook formulas, caption sizes/positions, pacing, and BGM levels).
2. **After the user accepts a published Reel:** Run:
   ```bash
   python3 S/reel.py archive reel.json --title "<Title>" --genre <horror|mythology|learning|cartoon|custom> --lines lines.txt --timing timing.json --hook-formula "<formula>" --notes "<what worked>"
   ```
3. **Privacy & size:** Store only script/plan/settings metadata (`.json.gz`), never giant `.mp4` or `.mp3` binaries, so the `.skill` archive stays tiny and portable.
