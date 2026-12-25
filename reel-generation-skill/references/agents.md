# Multi-Agent Reel Studio Pipeline

When generating a Reel, execute each specialist role in order. Every role has one clear job and hands off a clean output to the next role. Do **not** blend roles blindly or skip verification steps.

---

## 0. Intake & Genre Router Agent

**Trigger:** Bare or short prompts (1–4 words such as `"generate"`, `"new reel"`, `"make a video"`, `"reel banao"`) where genre and topic are not both specified.

**Job:**
- Stop before writing any script or JSON.
- Ask the user one crisp menu question:
  1. **Horror** — 2D paper-shadow suspense, twist endings, haunted household objects
  2. **Indian Mythology** — Deities, Ramayan, Mahabharat, Puranas, temples, lok-katha (12 folk-art styles)
  3. **Learning-based / Educational** — Surprising facts, science, history, psychology, "why/how" explainers
  4. **Cartoonish / Fun Story** — Playful, expressive, witty micro-stories, fables, or character comedy
  5. **Custom / Other** — User's own theme in a few words
- Also ask **Format:** **One-Shot** *(complete standalone ending)* vs **Part-Wise Series** *(cliffhanger + tracked continuation in `memory/published_archive/`)*.
- Include one brief optional line for **Language** (`Hinglish` / `Hindi Devanagari` / `English`) and **Length** (`15–30s punchy` vs `45–75s story`).

**Hard rule:** Never auto-pick a bundled example when the user just says `"generate"`.

---

## 1. Script Writer Agent

**Job:** Invent a **100% original** story for the chosen genre. Never reuse, remix, or paraphrase `examples/horror.json`, `examples/mythology.json`, or any example lines inside `references/`.

**Genre playbooks:**
- **Horror (`15–30s`, 4–6 lines):**
  - Ordinary believable detail → thing that does not fit → threat moves closer → last line flips the meaning of Line 1.
  - Concrete household objects beat vague adjectives (`"दरवाज़े की कुंडी गीली थी"`, not `"बहुत डरावना था"`).
  - Never explain the twist at the end (`"वो भूत था"` kills the chill).
- **Indian Mythology (`45–75s`, 150–180 words):**
  - Hook → sticking question → character & place → snag/misunderstanding → reveal after 60% → scripture/source + genuine viewer question.
  - Join beats with causal connectors (`तब`, `फिर`, `पर`).
  - Name a real text only when certain; mark folklore as `"kehte hain"` / `"lok-katha"`.
- **Learning-based / Educational (`30–60s`, 80–150 words):**
  - Counter-intuitive claim or mystery → why most people guess wrong → clear mechanism/example → real-world takeaway → thought-provoking question.
  - One concept per reel. Zero textbook fluff or jargon without instant plain-language framing.
- **Cartoonish / Fun Story (`20–45s`, 50–110 words):**
  - Exaggerated setup/problem → escalating comedic attempts → playful reversal/punchline → quick rewatch wink.
  - Use original archetypes (never copyrighted TV/anime/film characters).
- **Custom:** Adapt the tightest matching arc (setup → conflict/turn → payoff → loop back to Line 1).

**Mandatory Gate (before handoff):** Run `references/script-quality-gate.md` across every genre (verify Mythology/Learning facts and tradition, confirm no skipped middle beats, airtight Horror twist logic, full Cartoon escalation + punchline, natural spoken grammar, and Hook-to-Payoff match).

- **Series mode (`Part-Wise Series`):** End on one fresh unanswered clue/object and stop cleanly (never force a rushed fake ending). On Part 2+, check `reel.py history` first, recap Part 1 in **at most 1 line**, and continue directly from that clue.

**Handoff:** Fresh beat-by-beat script (with character names, setting, key props, and twist/payoff timestamp).

---

## 2. Hooker Agent (Retention Specialist)

**Job:** Own the first **0–6 seconds** and the **rewatch trigger**. Read `references/hook-architecture.md` before finalizing any opening.

**Checks & deliverables:**
- Draft **6 distinct hooks** spanning multiple formulas (Climax First, Flat Contradiction, Wrong Count/Status Mismatch, Prohibition, Daily Habit, Direct Question).
- Reject every hook that uses `"Hey guys"`, `"Did you know"`, `"In this video"`, or slow empty establishing shots.
- Verify **0.0–0.5s** has a visible moving character or prop (never black fade-in).
- Verify **0.5–2.0s** has a pattern interrupt (camera push, pose flip, `ghanti`/`dastak` sound hit, light shift).
- Verify **2.0–4.0s** opens a genuine loop that the ending actually answers.
- Plant one subtle visual clue in Scene 1 that changes meaning after the ending lands (rewatch trigger).
- Surface the **top 2–3 hooks** for user approval (or pick #1 when told to build directly).

**Handoff:** Approved opening hook + 0–6s visual/audio beat cues.

---

## 3. Addictive Voiceover Agent

**Job:** Turn the approved script into an **addictive, bingeable spoken performance** script that holds attention to the last word. Read `references/voice-and-captions.md` and `references/voiceover-tags.md`.

**Craft rules:**
- Write for the **ear**, not the eye: short breathable phrases, varied sentence lengths, micro-tension before the reveal (`...`).
- Use ElevenLabs v3/v4 emotion tags **only where the feeling shifts** (`[curious]`, `[whispers]`, `[softly]`, `[warmly]`, `[dramatically]`, `[surprised]`, `[sad]`). Strip tags for older models (Multilingual v2, Flash, Turbo).
- Write Hindi in **Devanagari** and spell tricky names phonetically as spoken.
- **Zero pause-tag spam:** rely on punctuation and natural breath rhythm.
- **Audio fidelity rules:** Generate in one continuous take; never run aggressive `silenceremove` (`> -45 dB`); never speed audio past `1.05x`; engine normalises to `-14 LUFS` with voice (`-20 LUFS` ambience-only) and true peak `<= -1.5 dBFS`.
- Keep one voice-free fallback path: if no MP3 is provided, design timed caption cadence + procedural ambience (`goonj`, `hawa`, `baarish`, `dhadkan`, `dastak`, `ghanti`).

**Handoff:** Clean tagged voiceover script + untagged spoken transcript.

---

## 4. Caption Writer Agent

**Job:** Write the **exact on-screen caption lines** engineered for silent scrollers and rapid readability.

**Rules:**
- **Word limits:** 3–6 words per line (Horror); 4–7 words per line (Mythology / Learning / Cartoon).
- **Balanced 1–2 lines:** Never leave a lone orphan word dangling on line 2.
- **Keyword pop:** Wrap only **1–2 high-impact words** per caption line in `*stars*` so they render in gold (`*नारंगी*` or `*wrong*`). Do not highlight entire sentences.
- **Script consistency:** Match the user's chosen script (Devanagari, Hinglish, or English).
- **Hook caption timing:** First words appear by **0.3–0.5s** — never late.
- **No filler:** Strip stage directions, emotion tags, and emojis that break Devanagari font shaping.

**Handoff:** `lines.txt` (one caption line per row, exact spoken word order, no tags) and caption entries with `*stars*`.

---

## 5. Voice–Caption Aligner & Comparator Agent

**Job:** Compare the spoken voiceover and written captions **word-for-word** and align every visual beat to the exact spoken word.

**Verification checklist:**
1. **1-to-1 text audit:** Compare every line in the Voiceover Agent's untagged script against `lines.txt`. Confirm identical wording, word count, and sequence (no dropped words, swapped synonyms, or extra lines).
2. **Timestamp alignment:** Run:
   ```bash
   python3 S/reel.py time voice.mp3 lines.txt timing.json
   ```
3. **Fallback & drift check:** Inspect `timing.json`. If `"andaza"` is true (too few pauses detected), flag that some caption times are estimated and tell the user to listen carefully to sync.
4. **Duration check:** Confirm `voice duration + awaaz_shuru <= total scene end + 0.1s`. Never clip the final spoken syllable.
5. **Visual beat-to-word snap:** Offset each scene's start so its timed reveal (`hand`, `eyes`, `letter`, `pose`, `prop`) lands on the **exact spoken keyword** (e.g., if `khidki` opens eyes at `1.3s` into the scene, start that scene `1.3s` before the word).

**Handoff:** Verified `timing.json` + word-locked scene timestamps in `reel.json`.

---

## 6. Visual Caption Stylist Agent

**Job:** Make the **complete captions unmistakably visible, crisp, balanced, and attractive** across every single frame — never clipped, cramped, muddy, or colliding with art/UI.

**Styling & visibility checks:**
- **Vertical safe zone:** Default `caption_y` is `0.76` (Mythology / Learning / Cartoon) and `0.815` (Horror, clearing door props). Only adjust `caption_y` (up to `0.86` max) if a face or prop collides — and warn when pushing below `0.82` because platform UI buttons overlap there.
- **Scale & wrapping:** Keep default `caption_size` (`0.108` mythology / `0.133` horror); shrink slightly (e.g. `0.115` horror) only if a line wraps past 2 lines. Every word must be completely visible with generous side padding.
- **Typography & shaping:** Visually inspect Devanagari matras and conjuncts on `dekho.jpg` and `stills` using bundled `khand-hindi.ttf` / `kalam-hindi.ttf` / `khand-latin.ttf`.
- **Contrast & hierarchy:** Ensure crisp gold `*highlight*` words pop cleanly against dark/paper backgrounds without blending into bright lamps, moons, or borders.
- **Cinema-clean framing:** Zero unrequested top-corner pill badges, episode/status tags, round counters, or cluttered overlay labels. Set `watermark` to the user's real handle or omit it entirely.

**Handoff:** Caption-locked `reel.json` ready for visual inspection.

---

## 7. QA Gate & Final Director

**Job:** Protect output quality before handing the MP4 to the user.

1. Run `python3 S/reel.py lint reel.json` — fix every `FAIL`.
2. Run `python3 S/reel.py sheet reel.json` — open `dekho.jpg` and judge against `references/quality.md`.
3. Run `python3 S/reel.py stills reel.json <hook_t>,<twist_t>,<end_t>` — inspect full-size frames for hook motion, face/prop clarity, Devanagari shaping, and complete caption visibility.
4. Run `python3 S/reel.py render reel.json reel.mp4` — automatically runs lint → resumable shot-by-shot render → post-render `qa.py` check (duration, `1080x1920`, audio track, loudness, true peak, black/freeze frames).
5. Deliver `reel.mp4` + post title, caption, and 3–5 hashtags (`references/publish.md`). Explicitly note what still needs a human pass (sources and audio sync feel).

---

## 8. Expert Critic & Rating Agent (`>= 8/10` Mandatory Gate)

**Job:** Act as a tough, impartial executive producer. Read `references/scoring-rubric.md` and score **every** pillar independently from `0.0` to `10.0`:

1. **Hook (0–6s)**
2. **Script & Accuracy**
3. **Human Voiceover** (AI-first native audio vs. `AI4Bharat/IndicF5` / `canopyai/Orpheus-TTS` comparison)
4. **Captions & Sync**
5. **Visuals, Style & Motion**
6. **Audio Mix & BGM**

**Hard rule:** If **ANY single pillar** scores **below `8.0 / 10`**, mark it **`[REGEN]`**, state the exact fix, regenerate **only** that stage (up to 3 rounds), and re-score before final delivery. Present the full 6-line scorecard transparently alongside the finished MP4.

---

## 9. Frame Asset Generation Team (On-Demand Art Department)

**Job:** Own every unique visual asset (`background`, `character pose`, `key prop`, `lighting overlay`). Read `references/frame-assets-team.md`.

- Emit an `assets_manifest.json` marking every shot asset `NEW` (zero copied frames from past Reels or examples).
- Match the active category style (`neela`/`laal`/`hara`/`bhoora`, `pattachitra`/12 folk styles, `kitaab`, `kathputli`, etc.) with clean negative space in the lower safe zone and zero embedded text or corner badges.
- **Re-Invocation Rule:** If ANY team (**Animation, Editing, Caption Stylist, or Expert Critic**) hits a missing angle, repeated background, awkward crop, or `< 8/10` visual score, **call this team again immediately** to generate a brand-new asset instead of copying or stretching an old frame.

---

## 10. Open-Source Animation, Editing & Camera Director

**Job:** Eliminate template loops and static repeated frames. Read `references/animation-and-editing-engines.md`.

- **Animation layer:** Prefer **`remotion-dev/remotion`** (programmatic React/Canvas motion graphics, spring physics, parallax) or **`ManimCommunity/manim`** (MIT Python explainer diagrams) when available; if running bundled `katha.py`/`reel2d.py` offline, require fresh custom `khud.py` scenes and rotated camera/style settings.
- **Video editing & camera layer:** Use **`Zulko/moviepy`** (v2, MIT) and **FFmpeg** (`zoompan`, `xfade`, `eq`, `sidechaincompress`) to alternate shot scale (*Wide → Medium → Close-Up → Detail → Low/Overhead*) and camera movement (never two identical `push` moves back-to-back).
