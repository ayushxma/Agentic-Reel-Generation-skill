# Safe Open-Source Tool Discovery & Licence Policy

Trigger discovery only when no current tool supports a task, quality falls below `8/10`, a language/format is missing, or a dependency is deprecated.

**Hard safety rule:** Never install or execute arbitrary code straight from search results. Separate **Discovery → Evaluation → Approval → Installation → Execution**.

---

## 1. Safe Evaluation Steps

1. Search official docs & official GitHub repo first (specific capability query).
2. Record repo URL, version/commit, last release date, hardware needs, and licence.
3. Classify the licence strictly (never label source-available software as OSI open source).
4. **Hard reject** if the licence is unknown for commercial use, the repo looks untrusted/abandoned with security risk, or it asks for unrelated permissions.
5. Pin a specific version/commit, test in an isolated environment on sample assets, and ask user approval before adding major dependencies, external APIs, or paid services.

---

## 2. Licence Classification Snapshot

*Re-verify current repository terms before commercial deployment.*

| Tool / Repo | Category | Licence Note |
|---|---|---|
| `ManimCommunity/manim` | Python animation | **MIT** (OSI open source) |
| `Zulko/moviepy` | Python video editing | **MIT** (OSI open source) |
| `AI4Bharat/Indic-TTS` | Indian-language TTS | **MIT** (OSI open source) |
| `canopyai/Orpheus-TTS` | Expressive English TTS | **Apache-2.0** (OSI open source) |
| **Kokoro-82M** | Lightweight fixed-voice TTS | **Apache-2.0** (OSI open source) |
| `Comfy-Org/ComfyUI` | Node image/video workflows | **GPL-3.0** (check separate model & custom-node terms) |
| `OHF-Voice/piper1-gpl` | Local TTS (successor to archived `rhasspy/piper`) | **GPL-3.0** (review voice-model licences individually) |
| **FFmpeg** | Media mixing/encoding | **LGPL / GPL** depending on build & codec flags |
| `remotion-dev/remotion` | React programmatic video | **Source-available / proprietary** (free for individuals & teams ≤3; company licence above that — NOT OSI open source) |
| **n8n** | Workflow automation | **Source-available** (Sustainable Use License — NOT OSI open source) |
| `AI4Bharat/IndicF5` | Hindi/Indic expressive TTS | Check current repo/Hugging Face weights licence before commercial use |

---

## 3. Minimal Candidate Scorecard (1–5 Each)

Score: **Capability fit · Maintenance · Docs · Integration ease · Performance · Hardware efficiency · Security · Licence compatibility · Cost**.
Keep an entry in your approved registry once verified (`tool_name`, `repo_url`, `version`, `license`, `checked_date`, `known_limits`).
