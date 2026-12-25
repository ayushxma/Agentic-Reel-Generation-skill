---
name: reel-generation-skill
metadata:
  author: Ayush Maurya
  version: "3.5"
description: Make finished 9:16 animated Reels and YouTube Shorts entirely in code, from a 1-4 word prompt to final 1080x1920 MP4, with Hindi/Hinglish/English word-by-word captions, synthesised ambience, optional voiceover, and a set of specialist roles. Supports Horror, Indian Mythology (12 folk-art styles), Learning-based/Educational, Cartoonish/Fun Stories, and Custom concepts. Use whenever the user says generate, asks for a reel, short, vertical video, story video, script, hook, or voiceover.
---

# Reel Generation

Revision maintained by Ayush Maurya. Original credits and terms are in THIRD_PARTY_NOTICE.txt.

Idea to MP4. The default Python renderer and optional Blender backend produce 1080x1920 video with H.264 and AAC. No image or video model is required.

Reply in the user's language and script. Show them choices, story, hooks, stills, and video — not internal commands or file names.

## 1. Short-Prompt Intake (Always Run First on Bare Prompts)

If the user gives a short or vague prompt (1–4 words such as `"generate"`, `"make a reel"`, `"new video"`, or `"reel banao"` without naming a genre **and** topic):

**STOP — do NOT generate immediately and do NOT copy any bundled example.**

Ask one crisp question to let them pick the kind of video:

- **Horror** — Default: **`neela`** *(plus `laal`, `hara`, `bhoora`)* — preview: `assets/style_previews/horror_neela_default.jpg`
- **Indian Mythology** — Default: **`pattachitra`** *(plus `andheri`, `tanjore`, `pahari`, `chhaya`, `kalighat`, `madhubani`, `gond`, `warli`, `kathputli`, `kitaab`, `watercolor`)* — preview: `assets/style_previews/mythology_pattachitra_default.jpg`
- **Learning-based / Educational** — Default: **`kitaab`** *(plus `watercolor`, `warli`, `andheri`)* — preview: `assets/style_previews/learning_kitaab_default.jpg`
- **Cartoonish / Fun Story** — Default: **`kathputli`** *(plus `kitaab`, `watercolor`, `gond`)* — preview: `assets/style_previews/cartoon_kathputli_default.jpg`
- **Mystery** — Fair clues, controlled reveal, logical payoff (default: **`andheri`** / `neela` — see `references/extra-genres.md`)
- **Comedy** — Crisp timing, escalating setup, earned reversal (default: **`kathputli`** / `kitaab` — see `references/extra-genres.md`)
- **Emotional / Motivational** — Specific human moment, grounded arc (default: **`watercolor`** / `pahari` — see `references/extra-genres.md`)
- **Custom / Other** — Anything else (ask for 1 line on the mood or theme; warn honestly if custom `khud.py` drawing adds build time)

In the same message, also ask **Format**:
- **One-Shot** — Complete standalone Reel with a full ending/payoff
- **Part-Wise Series** — Multi-part story ending on a cliffhanger/new clue (Part 1, Part 2, ... tracked in `memory/published_archive/` so the next part picks up seamlessly)

Optionally offer a quick 1-line preference in the same message: language (`Hinglish` / `Hindi Devanagari` / `English`) and length (`Short 15–30s` or `Story 45–75s`).

If the user already named both genre and topic (e.g. `"horror reel about a mirror"`), skip the intake question and go straight to Step 2 of the workflow.

## 2. Anti-Repeat / Fresh Idea Mandate (Critical)

- **NEVER reuse, copy, remix, or paraphrase** the bundled example stories (`examples/horror.json` dead postman / डाकिया, `examples/mythology.json` Hanuman / sindoor) or any sample story lines inside `references/*.md`.
- Those example files exist **strictly as JSON schema references** so you know the valid field names and structure.
- **Mandatory 3-Point Originality Lock (before scripting Line 1):**
  1. Run `python3 S/reel.py history` and build a **Banned List** of every past title, character archetype, setting, core object/prop, twist mechanic, and hook wording (plus both bundled examples: dead postman/letter and Hanuman/sindoor).
  2. Draft **3 completely different brand-new concepts** (different world/location, different hero object, different twist/conflict) and pick the freshest one (or let the user pick).
  3. Reject and re-brainstorm if **any** core element overlaps with a prior Reel or example.

See `references/styles-catalog.md` for all style options, defaults, and compressed preview paths (`assets/style_previews/`).

## 3. Pick the World & Engine

| Genre Request | Engine (`"world"`) | Visual Approach | Read |
|---|---|---|---|
| **Indian Mythology** (deity, temple, epic, Purana, lok-katha) | `mythology` | 12 Indian folk-art styles (`pattachitra`, `madhubani`, `warli`, `kalighat`, `gond`, `pahari`, `tanjore`, `kathputli`, `kitaab`, `watercolor`, `chhaya`, `andheri`) | `references/mythology.md` |
| **Horror** (ghost, mystery, suspense, scary) | `horror` | 2D paper-shadow horror with 4 colour moods (`neela`, `laal`, `hara`, `bhoora`) | `references/horror.md` |
| **Learning-based / Educational** | `mythology` (styled) | Clean visual styles like `kitaab`, `watercolor`, or `warli`, plus custom `khud.py` diagrams/props | `references/mythology.md` + `references/agents.md` |
| **Cartoonish / Fun Story** | `mythology` (styled) | Expressive styles like `kathputli`, `kitaab`, or `watercolor`, plus custom `khud.py` characters/props | `references/mythology.md` + `references/agents.md` |
| **Custom / Other** | Closest fit + `khud.py` | Warn that custom-drawn scenes take longer; verify 3 timestamps with `stills` | `references/mythology.md` or `references/horror.md` |

Note: Tell the user transparently when a Learning, Cartoonish, or Custom topic uses the procedural folk/comic engine (`kitaab`, `kathputli`, `watercolor`, `warli`) or custom `khud.py` drawings, because the built-in cast library focuses on Mythology and Horror silhouettes.

## 4. Specialist Multi-Agent Pipeline

Read `references/agents.md` for full role contracts, handoffs, and QA checklists. Use these specialist roles as needed. Several roles contribute to the same production stage:

1. **Intake & Genre Router** — Turns a 1–4 word prompt into a fast genre pick (plus optional language/length).
2. **Script Writer Agent** — Writes a brand-new, genre-native story (Horror, Indian Mythology, Learning-based, Cartoonish, or Custom) using `references/story.md`.
3. **Hooker Agent** — Designs the 0–2s Frame-1 motion, 0–6s open loop, and rewatch trigger using `references/hook-architecture.md`. Drafts 6 hooks and surfaces the best 2–3.
4. **Addictive Voiceover Agent** — Builds a structured human-emotion performance script (tone, breath, shock, whisper, warmth, confidence). Uses **native AI audio FIRST** (`references/voice-and-engine-strategy.md`), compares against verified open-source GitHub speaker repos (`AI4Bharat/IndicF5` for Hindi/Indian languages, `canopyai/Orpheus-TTS` / Kokoro-82M for English), and swaps in the GitHub repo voice whenever AI audio scores `< 8/10`.
5. **Caption Writer Agent** — Writes punchy, complete 1–2 line captions (3–6 words horror; 4–7 words mythology/learning/cartoon) with 1–2 `*gold*` emphasis words and zero orphan words.
6. **Voice–Caption Aligner & Comparator Agent** — Compares voiceover words against `lines.txt` and captions 1-to-1, runs `reel.py time`, catches `andaza` fallback warnings, and snaps visual reveals to exact spoken word timestamps.
7. **Visual Caption Stylist Agent** — Ensures complete captions are crisp, attractive, readable, and unobstructed (`caption_y`, `caption_size`, Devanagari conjunct shaping, safe-zone clearance, zero corner clutter).
7b. **Frame Asset Generation Team (`references/frame-assets-team.md`)** — Dedicated on-demand art team generating unique, style-locked 9:16 visual frame assets for every shot (zero recycled frames). Any downstream team (**Animation, Editing, Caption Stylist, or Expert Critic**) MUST call this team again whenever a missing, flat, or repeated frame appears.
7c. **Animation & Editing / Camera Engine (`references/animation-and-editing-engines.md`)** — Avoids template/frame loops by pairing fresh assets with open-source engines: **`remotion-dev/remotion`** (motion graphics/kinetic typography/spring physics), **`ManimCommunity/manim`** (learning/explainer diagrams), **`Zulko/moviepy`** + **FFmpeg** (camera angles, `zoompan`, Ken Burns, `xfade`, color grades), rotating shot scale & camera move every 3–4s.
8. **QA Gate & Director** — Runs `reel.py lint`, inspects `dekho.jpg` against `references/quality.md`, checks timed stills, renders final MP4, and runs `reel.py check`.
9. **Expert Critic / Rating Agent (`references/scoring-rubric.md`)** — Scores **every pillar** out of 10 (**Hook, Script & Accuracy, Human Voiceover, Captions & Sync, Visuals & Motion, Audio Mix & BGM**). Any pillar scoring **below `8.0/10`** MUST be rejected and regenerated before final delivery.

## Blender art and rendering

When the user requests Blender, cinematic 3D assets or procedural textures,
read `blender/SKILL.md` and `references/blender-workflow.md`. Select
`--backend blender` for sheet, stills and render. Check availability with
`reel.py blender-doctor`. Use `reel.py blender-assets` to export editable
scenes. Inspect the preview before the full render. The default auto backend uses Blender when available and the existing Python renderer otherwise.

## 5. Build Workflow

`S` is this skill's `scripts` folder. Work in a fresh folder such as `~/reel/<name>`; the skill folder stays untouched.

1. **Setup.** `python3 S/reel.py doctor`
2. **Intake (if short prompt).** Ask the genre picker above and wait for the reply before writing any story.
3. **History Check, Story & Hooks (Script Writer + Hooker Agent).** Run `python3 S/reel.py history` first to review `memory/published_archive/` so you reuse winning patterns and never repeat already-published topics. Read `references/story.md`, `references/hook-architecture.md`, `references/script-quality-gate.md`, and `references/agents.md`. **Run the Script Accuracy & Anti-Skip Gate** (verify facts/sources for Mythology & Learning, confirm zero skipped middle beats across every genre, and show a concise beat check) **before** generating voiceover. Show the fresh original script with 2–3 alternative hooks and wait for approval. If the user said to just make it, choose the strongest hook and continue.
4. **Voiceover, BGM & Captions (Voiceover + Caption Writer + Aligner).** Read `references/voice-and-captions.md` and `references/voiceover-tags.md`. Write one clean spoken/caption line per row to `lines.txt` (no tags, no `*stars*`). **Always generate `voice.mp3` automatically** with `python3 S/reel.py voice lines.txt voice.mp3 --genre <horror|mythology|learning|cartoon>` (uses ElevenLabs if `ELEVENLABS_API_KEY` is set, otherwise free neural `edge-tts`, then `gTTS`), then run `python3 S/reel.py time voice.mp3 lines.txt timing.json` and set `"audio": "voice.mp3"`, `"timing": "timing.json"` in `reel.json`. Background music (`bgm_horror`, `bgm_mythology`, `bgm_learning`, `bgm_cartoon`) is added automatically and sidechain-ducked under speech (`"bgm": "auto"` by default; set `"bgm_level"` to tune or `"bgm": false` only if explicitly requested).
5. **Plan.** Write a **fresh** `reel.json` from the world reference (`references/mythology.md` or `references/horror.md`). Check `examples/` strictly for JSON syntax/schema — never copy their stories, characters, or lines. Apply the Visual Caption Stylist rules for `caption_y`, `caption_size`, and `*highlight*` emphasis.
6. **Look.** `reel.py sheet reel.json`, then open `dekho.jpg` and judge it against `references/quality.md`. Use `reel.py stills reel.json 0.3,1.5,...` for the hook and twist moments. Fix and repeat until it passes. This step decides the quality.
7. **Render.** `reel.py render reel.json reel.mp4`. Fix every FAIL; fix each WARN or explain why it stays. Rendering runs shot by shot and resumes automatically if stopped. Create a fresh review packet with `python3 qa/fresh_qa_runner.py output/final.mp4 --spec work/reel.json --out qa/review` and obtain an independent review before archiving.
8. **Deliver & Archive on Acceptance.** Build a fresh review packet with the final video and plan, obtain an independent response, and follow README_V3.md before archiving. Hand over the MP4 plus post title, caption, and 3-5 hashtags. Once the user **accepts/approves** the published video and independent review has passed, run `python3 S/reel.py archive reel.json --title "<Title>" --genre <horror|mythology|learning|cartoon|custom> --lines lines.txt --timing timing.json --hook-formula "<formula>" --notes "<what worked>" --review-packet qa/review --review-response qa/review/review-response.json` to gzip-compress and store its metadata inside `memory/published_archive/` for future Reels. Deliver: Hand over the MP4 plus post title, caption, and 3–5 hashtags from `references/publish.md`. State clearly what still needs human checking: scripture/fact sources and how the voice sync sounds (since you cannot hear audio).

## Fixed Rules

- **Fresh ideas only:** Never recycle bundled example plots or lines.
- **One reel = one focus:** Answer one question or deliver one turn. Save the rest for part 2.
- **Visual discipline:** One visual style per mythology/learning/cartoon reel; at most two colour moods per horror reel. Clean cinema-style framing with zero top-corner badges, pill tags, or overlay clutter.
- **Audio & captions:** Target `-14 LUFS` with voice (`-20 LUFS` ambience-only). Never spam pause tags, never run aggressive `silenceremove` (`> -45 dB`), and never speed voiceover beyond `1.05x`. Keep captions inside the safe zone and fully readable without covering faces or key props.
- **Accuracy & respect:** Never invent a scripture or factual citation; mark folk belief as "kehte hain".
- **Safety:** No gore, harm to children, mockery of deities or communities, real people, or copyrighted characters from films, shows, or other creators.
- **Rights:** No music recordings the user has no rights to; no promise of views.

## Additional Standards

- **Character, Environment & Asset Provenance:** Use `references/character-and-asset-schemas.md` (`character_bible.json`, `environment_bible.json`, `rights_report.json`) for recurring series characters and rights-aware asset tracking.
- **Safe Open-Source Tool Discovery & Licences:** Follow `references/oss-discovery-and-licenses.md` before adopting any new repo (distinguish OSI open source vs. GPL vs. source-available like Remotion/n8n; never install unreviewed code).
- **Real Analytics Loop:** When the user supplies authorized IG/YT metrics, record them via `reel.py archive ... --views ... --completion-pct ... --shares ... --saves ... --experiment ...` (never fabricate metrics).


## Production reliability update (v2)

Before producing a Reel, read `references/production-reliability.md` and follow its gates.
The bundled renderer currently has two implemented visual worlds: `mythology` (`katha.py`)
and `horror` (`reel2d.py`). Learning, cartoon, comedy, mystery and emotional are
**creative genres**, not separate render engines yet; select an implemented world/style
and do not claim a dedicated engine exists unless an adapter is installed and passes
the adapter contract tests.

### Required preflight
1. Run `python3 S/reel.py doctor` to check dependencies. It must not silently install
   packages into the user's global Python environment.
2. Run `python3 -m unittest discover -s tests -v` from the skill root.
3. Validate the Reel JSON with `python3 S/reel.py lint reel.json`.
4. For mythology and educational content, attach a research report with source URLs,
   claim-by-claim confidence, and a distinction between scripture, historical evidence,
   folklore and interpretation.
5. For a series, initialize and read only its own bible under
   `memory/series/<series_id>/series_bible.json`. Update canon only after the
   user approves the episode direction. For a standalone reel, load no series
   bible and omit the series label.
6. Run render and post-render QA. Label any subjective score as an editorial assessment;
   never present it as an automated measurement.

### Production evidence
Every final delivery must distinguish:
- **Measured:** dimensions, duration, audio track, loudness/peak, black/frozen frames.
- **Checked by the agent:** story logic, caption wording, source consistency, visual continuity.
- **Human review recommended:** voice emotion, cultural sensitivity, factual nuance,
  copyright/likeness concerns and final platform presentation.

See `references/production-reliability.md`, `references/research-and-continuity.md`,
and `references/engine-adapter-contract.md`.

## V3 architecture and file map

### What the existing Python modules do
- `scripts/reel.py`: user-facing CLI entry point; routes doctor, voice, timing, lint, render, check, archive, and history commands.
- `scripts/katha.py`: mythology visual-world renderer; composes scenes using `chitra.py`.
- `scripts/reel2d.py`: horror visual-world renderer; composes scenes using `chhaya.py` and `drishya.py`.
- `scripts/chitra.py`: illustration primitives and visual styles used by mythology scenes.
- `scripts/chhaya.py`: raster/Cairo drawing, masks, lighting, and shadow primitives used by horror scenes.
- `scripts/drishya.py`: reusable horror scene/setting construction.
- `scripts/kuaan.py`: a concrete reusable animated well scene example; not a mandatory pipeline step.
- `scripts/parts.py`: shared drawing primitives and environment shapes used by visual modules.
- `scripts/jodo.py`: renders shot segments and joins video/audio using FFmpeg.
- `scripts/dhwani.py`: procedural ambience, sound effects, and background music beds.
- `scripts/tts.py`: voice-generation adapter/fallback chain; quality depends on configured providers and installed models.
- `scripts/awaaz.py`: estimates speech activity and aligns voiceover to lines; timing is an estimate and needs review.
- `scripts/caption.py`: Hindi/English caption rendering and word-highlight support.
- `scripts/qa.py`: existing mechanical plan/video checks; not a substitute for independent editorial review.
- `scripts/zaroori.py`: dependency doctor; checks by default and installs only with explicit opt-in.
- `scripts/archive.py`: stores accepted/published Reel metadata and assets for reuse.
- `scripts/handoff.py`: V3 SHA-256 artifact manifest creation and verification.
- `scripts/reel_lint_v3.py`: checks story-architecture notes such as open loop, closing beat, and rewatch trigger.

### V3 directories
- `agents/`: one role contract per agent; `references/agents.md` is the index.
- `config/`: single source of truth for caption, audio, safe-zone, style-lock, style availability, and quality thresholds.
- `stages/contracts.json`: artifact ownership, handoff dependencies, and mutability policy.
- `qa/`: release gates and a fresh-review packet builder. The packet builder does not call an external model; a separate reviewer or human must complete the review.
- `memory/wins-log.md`: evidence-based learning log. Add a row only after independent PASS.
- `memory/style-change-requests.jsonl`: audit trail for proposed style-lock changes.

### Capability truth
Only the mythology and horror visual renderers are currently implemented as dedicated visual worlds. Other creative genres may be scripted, but they are not automatically separate render engines. External image/video providers and independent AI review are not assumed to exist unless configured and tested. A generated QA packet is not a QA PASS.


## Blender files

See `blender/scene_builder.py`, `scripts/blender_backend.py` and `config/blender.json` for the optional backend.

## Series and standalone reels

Every plan has a `series_id` field. Set it to null for a standalone reel and
omit `part_number` and `label`. For a series, use the approved series ID and a
positive integer `part_number`. An optional `label` replaces the default
Part N badge. The CLI rejects series badges on standalone plans.

Use `reel.py series init ID --title "Title"` after the user approves a new
series. Read its bible with `reel.py series show ID`. Keep established canon
separate from planned ideas. Never import another series's canon.

Use `reel.py history` for global originality comparisons, `reel.py history
--series ID` for a series's episodes, and `reel.py history --oneshot` for
standalone history. Avoid repeating distinctive premises and twists across
reels while allowing ordinary settings and props. Continue established
characters and clues only within the selected series.

Watermarks are opt-in. Set `watermark` to the user's handle in the plan when
requested. The default is clean output.

## Backend fallback

Use `--backend legacy` for the built-in renderer. Auto mode reports Blender process failures and falls back. Blender shots are cached for resume. Inspect previews and final output after a fallback.

## Art quality and inspection

Before building visuals, read `references/art-quality-workflow.md`.
Use the relevant bundled Blender skills and CC0 assets when Blender is
available. Preview the shots and refine them against the approved brief.
The independent Inspector follows `references/art-review-rubric.md` and
records evidence from the actual video. Release review requires art evidence
and an asset manifest. Built in rendering remains available without Blender.
