# Human-Quality Voiceover Engine Strategy (AI-First + Open-Source GitHub Fallbacks)

Never settle for flat, computerized narration. Follow this **strict priority order** and **head-to-head comparison rule** for every Reel:

---

## Priority 1 — Native AI Audio / Speech Tool (ALWAYS TRY FIRST)

If the AI platform running this skill has a **native audio / speech generation capability** (for example: built-in Gemini speech generation, ElevenLabs v3/v4 API, or a host voice model):

1. Write a **Structured Human Performance Script** instead of flat plain text:
   - **Tone arc:** Mark opening curiosity, rising tension, quiet secret, shock beat, and warm/confident closing.
   - **Breath & micro-pauses:** Use natural punctuation (`,`, `...`, `।`, `?`) and occasional breath/pause cues right before the twist — never spam pause tags.
   - **Emotion palette:** `[curious]`, `[whispers]`, `[softly]`, `[warmly]`, `[tense]`, `[surprised]`, `[gasps]`, `[sad]`, `[confident]`, `[playfully]`.
   - **Pronunciation:** Write Hindi in **Devanagari** and spell tricky names phonetically as spoken.
2. Generate `voice_ai.mp3` (or `.wav`) in **one continuous take** so vocal tone and room resonance never jump between lines.
3. Score `voice_ai.mp3` with the **Expert Critic (`references/scoring-rubric.md`)** on human warmth, emotion shifts, breath pacing, pronunciation, and clipping.

---

## Priority 2 — Verified Open-Source GitHub Speaker Repos (Compare & Replace If < 8/10)

If the AI platform **cannot** generate native audio—**OR** its audio scores **below `8/10`** (too flat, robotic, or mispronounced)—use the best matching **open-source expressive GitHub repo** and **compare outputs before picking the winner**:

### Hindi & Indian Languages (11 languages)
- **`AI4Bharat/IndicF5`** — `https://github.com/AI4Bharat/IndicF5`
  - Near-human polyglot TTS trained on 1,417 hours of Rasa, IndicTTS, LIMMITS, and IndicVoices-R (~0.35B params).
  - Takes 3 inputs: text, a short expressive reference clip (`ref_audio_path`), and its transcript (`ref_text`) — lets you guide natural breath, warmth, suspense, or confidence directly!
  - *Setup note:* Works best in Python 3.10 + PyTorch/CUDA (`pip install git+https://github.com/ai4bharat/IndicF5.git`).
- **`AI4Bharat/Indic-TTS`** — `https://github.com/AI4Bharat/Indic-TTS`
  - MIT-licensed Indian language TTS backup when IndicF5 isn't available.

### Expressive English & Nonverbal Emotion Tags
- **`canopyai/Orpheus-TTS`** — `https://github.com/canopyai/Orpheus-TTS`
  - Apache-2.0 Llama-3B speech model supporting natural human intonation, emotion, and inline nonverbal cues (`<laugh>`, `<sigh>`, `<gasp>`).
- **Kokoro-82M** — Apache-2.0, lightweight 82M-param fixed-voice English model for fast local CPU/small-GPU setups (for **Hindi**, prefer **IndicF5** instead because Kokoro's Hindi voices have far smaller training data).

### Head-to-Head Comparison Rule
When both `voice_ai` and an open-source repo voice (`voice_oss`) are available:
1. Score both on **Naturalness**, **Emotion Shifts**, **Pronunciation**, **Breath/Pacing**, and **Clean Audio Quality**.
2. Pick the **higher scorer** — if `voice_ai` is `< 8/10` and `voice_oss` beats it, **replace `voice.mp3` with `voice_oss`** immediately.

---

## Priority 3 — Emergency Last-Resort Fallback (Only When Zero GPU / Zero Native Audio)

Only if **neither** native AI audio **nor** any local open-source GitHub repo can run in the current sandbox (e.g. CPU-only container with no GPU/weights/API key):
- Use `scripts/tts.py` (`edge-tts` / `gTTS`) strictly as a **draft preview placeholder**.
- **Explicitly warn the user** that the fallback voice is a draft below the human-emotion bar (`< 8/10`), and hand them the ready-to-paste **Structured Human Performance Script** so they can generate the final human take via native AI speech, `IndicF5`, `Orpheus-TTS`, or ElevenLabs and drop it in as `voice.mp3`.
