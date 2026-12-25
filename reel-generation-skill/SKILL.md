---
name: reel-generation-skill
description: Make finished 9:16 animated Reels and YouTube Shorts entirely in code, from a 1-4 word prompt to final 1080x1920 MP4, with Hindi/Hinglish/English word-by-word captions, synthesised ambience, optional voiceover, and an 8-role multi-agent pipeline (Intake Router, Script Writer, Hooker, Addictive Voiceover, Caption Writer, Voice-Caption Aligner, Visual Caption Stylist, QA Director). Supports Horror, Indian Mythology (12 folk-art styles), Learning-based/Educational, Cartoonish/Fun Stories, and Custom concepts. Use whenever the user says generate, asks for a reel, short, vertical video, story video, script, hook, or voiceover.
---

# Reel Generation

Idea to MP4. Every frame is drawn by the bundled Python engine, so no image or video model is needed. Output: 1080x1920, H.264, AAC.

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

Read `references/agents.md` for full role contracts, handoffs, and QA checklists. Every Reel runs through these specialist roles in order:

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

## 5. Build Workflow

`S` is this skill's `scripts` folder. Work in a fresh folder such as `~/reel/<name>`; the skill folder stays untouched.

1. **Setup.** `python3 S/reel.py doctor`
2. **Intake (if short prompt).** Ask the genre picker above and wait for the reply before writing any story.
3. **History Check, Story & Hooks (Script Writer + Hooker Agent).** Run `python3 S/reel.py history` first to review `memory/published_archive/` so you reuse winning patterns and never repeat already-published topics. Read `references/story.md`, `references/hook-architecture.md`, `references/script-quality-gate.md`, and `references/agents.md`. **Run the Script Accuracy & Anti-Skip Gate** (verify facts/sources for Mythology & Learning, confirm zero skipped middle beats across every genre, and show a concise beat check) **before** generating voiceover. Show the fresh original script with 2–3 alternative hooks and wait for approval. If the user said to just make it, choose the strongest hook and continue.
4. **Voiceover, BGM & Captions (Voiceover + Caption Writer + Aligner).** Read `references/voice-and-captions.md` and `references/voiceover-tags.md`. Write one clean spoken/caption line per row to `lines.txt` (no tags, no `*stars*`). **Always generate `voice.mp3` automatically** with `python3 S/reel.py voice lines.txt voice.mp3 --genre <horror|mythology|learning|cartoon>` (uses ElevenLabs if `ELEVENLABS_API_KEY` is set, otherwise free neural `edge-tts`, then `gTTS`), then run `python3 S/reel.py time voice.mp3 lines.txt timing.json` and set `"audio": "voice.mp3"`, `"timing": "timing.json"` in `reel.json`. Background music (`bgm_horror`, `bgm_mythology`, `bgm_learning`, `bgm_cartoon`) is added automatically and sidechain-ducked under speech (`"bgm": "auto"` by default; set `"bgm_level"` to tune or `"bgm": false` only if explicitly requested).
5. **Plan.** Write a **fresh** `reel.json` from the world reference (`references/mythology.md` or `references/horror.md`). Check `examples/` strictly for JSON syntax/schema — never copy their stories, characters, or lines. Apply the Visual Caption Stylist rules for `caption_y`, `caption_size`, and `*highlight*` emphasis.
6. **Look.** `reel.py sheet reel.json`, then open `dekho.jpg` and judge it against `references/quality.md`. Use `reel.py stills reel.json 0.3,1.5,...` for the hook and twist moments. Fix and repeat until it passes. This step decides the quality.
7. **Render.** `reel.py render reel.json reel.mp4`. Fix every FAIL; fix each WARN or explain why it stays. Rendering runs shot by shot and resumes automatically if stopped.
8. **Deliver & Archive on Acceptance.** Hand over the MP4 plus post title, caption, and 3-5 hashtags. Once the user **accepts/approves** the published video, run `python3 S/reel.py archive reel.json --title "<Title>" --genre <horror|mythology|learning|cartoon|custom> --lines lines.txt --timing timing.json --hook-formula "<formula>" --notes "<what worked>"` to gzip-compress and store its metadata inside `memory/published_archive/` for future Reels. Deliver: Hand over the MP4 plus post title, caption, and 3–5 hashtags from `references/publish.md`. State clearly what still needs human checking: scripture/fact sources and how the voice sync sounds (since you cannot hear audio).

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
- **Optional API / Companion Skill Hooks:** Unconnected features (like Instagram/YouTube Analytics APIs) are intentionally kept disabled — never run or fake them. If the user later provides an API key or installs a companion analytics/publishing/media skill, attach it to the reserved slot (`"analytics": null` in `memory/published_archive/`, `ELEVENLABS_API_KEY` in `tts.py`) and use it wisely without breaking offline defaults.
