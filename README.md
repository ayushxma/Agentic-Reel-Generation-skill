[readme.md](https://github.com/user-attachments/files/36851641/readme.md)
# Agentic Reel Generation Skill






Generate finished **9:16 animated Reels and YouTube Shorts (`1080×1920`, H.264/AAC)** entirely in code — from a 1–4 word prompt to final video with Hindi/Hinglish/English word-by-word captions, procedural ambience, optional voiceover, and an audited multi-agent pipeline. No external image or video generation models required.

| Mythology (`pattachitra`) | Horror (`neela`) | Learning (`kitaab`) | Cartoon (`kathputli`) |
| :---: | :---: | :---: | :---: |
|  |  |  |  |

---

## Highlights

- **Two built-in 2D visual worlds:** **Indian Mythology** (`12` folk-art styles: `pattachitra`, `madhubani`, `warli`, `kalighat`, `gond`, `pahari`, `tanjore`, `kathputli`, `kitaab`, `watercolor`, `chhaya`, `andheri`) and **Paper-Shadow Horror** (`4` moods: `neela`, `laal`, `hara`, `bhoora`), extensible via `examples/khud.py`.
- **Optional Blender (EEVEE) backend:** Auto-falls back to the Python renderer when Blender is unavailable (`--backend auto | legacy | blender`), bundled with 10 vendored `blender-skills` and CC0 Poly Haven PBR/HDRI/prop assets.
- **13-role multi-agent workflow:** Dedicated contracts in `agents/` covering intake routing, scripting, retention hooks, voiceover (`ElevenLabs → edge-tts → gTTS`), captions, alignment, styling, assets, animation, continuity, QA gating, expert critique (`≥ 8.0/10` per pillar), and release evidence.
- **Reproducible stage contracts:** `stages/contracts.json` tracks SHA-256 hashes across `brief → research → script → style → timing → render → release-qa`, while `config/style_lock.json` prevents unapproved visual drift.
- **Broadcast-ready audio & captions:** Targets `-14.0 LUFS` with voice (`-20.0 LUFS` ambience-only, `-1.5 dBFS` peak), Devanagari shaping via bundled `Khand`/`Kalam` fonts, and safe-zone caption placement.
- **8 blocking QA gates & archive memory:** `qa/fresh_qa_runner.py` produces independent review packets (`NEEDS_HUMAN_REVIEW` if unreviewed), and `memory/published_archive/` stores gzipped `.json.gz` snapshots so new scripts never repeat past ideas.

---

## Quick Start

```bash
git clone https://github.com/ayushxma/Agentic-Reel-Generation-skill.git
cd Agentic-Reel-Generation-skill

# Verify dependencies (no silent global installs)
python3 scripts/reel.py doctor

# Generate voiceover & align captions
python3 scripts/reel.py voice lines.txt voice.mp3 --genre horror
python3 scripts/reel.py time voice.mp3 lines.txt timing.json

# Lint plan, inspect contact sheet / stills, and render
python3 scripts/reel.py lint reel.json
python3 scripts/reel.py sheet reel.json
python3 scripts/reel.py stills reel.json 0.5,4,8
python3 scripts/reel.py render reel.json reel.mp4       # add --backend blender to force 3D
python3 scripts/reel.py check reel.json reel.mp4

# Run independent QA packet & archive accepted metadata
python3 qa/fresh_qa_runner.py output/final.mp4 --spec work/reel.json --out qa/review
python3 scripts/reel.py archive reel.json --title "Title" --genre horror --lines lines.txt --timing timing.json
```

**Other CLI commands:** `history [--oneshot | --series ID]`, `series init/show`, `blender-doctor`, `blender-assets`, and `blender-asset-qa`.

---

## Structure

```text
├── SKILL.md                 # Core skill spec (v3.5)
├── config.example.json      # Starter config (1080×1920, 30 fps, edge-tts)
├── config/                  # Audio, Blender, branding, caption, quality & style-lock JSONs
├── agents/                  # 13 specialist agent role contracts
├── scripts/                 # 25 Python CLI/render/audio/caption/QA modules + fonts/
├── blender/                 # Optional Blender scene builder (GPL-3.0-or-later)
├── assets/                  # Reference board, style previews & CC0 Poly Haven assets
├── qa/ & stages/            # 8 blocking release gates & SHA-256 stage contracts
├── schemas/ & references/   # JSON schemas & 25 production/art/voice guides
├── examples/ & memory/      # Schema templates (do not reuse stories) & .json.gz archive
├── tests/                   # Unit tests (test_reel_lint.py, test_v3_foundation.py)
└── vendor/blender-skills/   # 10 MIT-licensed Blender skills (EL4CTEO)
```

---

## Testing

```bash
python3 -m unittest discover -s tests -v
```

---

## Licenses

| Component | License | Source |
| :--- | :--- | :--- |
| Core repository | **MIT** | [LICENSE](https://www.google.com/search?q=LICENSE) — © 2026 `ayushxma` |
| `blender/scene_builder.py` | **GPL-3.0-or-later** | [blender/LICENSE.md](https://www.google.com/search?q=blender%2FLICENSE.md) — © 2026 Ayush Maurya |
| `vendor/blender-skills/` | **MIT** | [EL4CTEO/blender-skills](https://www.google.com/search?q=https%3A%2F%2Fgithub.com%2FEL4CTEO%2Fblender-skills) |
| `scripts/fonts/` (`Khand`, `Kalam`) | **SIL OFL 1.1** | [scripts/fonts/OFL.txt](https://www.google.com/search?q=scripts%2Ffonts%2FOFL.txt) — Indian Type Foundry |
| `assets/polyhaven/` | **CC0-1.0** | [Poly Haven](https://www.google.com/search?q=https%3A%2F%2Fpolyhaven.com) — [manifest.json](https://www.google.com/search?q=assets%2Fpolyhaven%2Fmanifest.json) |
