# Voice and captions

## Voiceover text
Give the approved script with ElevenLabs v3 audio tags: `[curious]`, `[whispers]`, `[softly]`, `[warmly]`, `[sad]`, `[dramatically]`, `[short pause]`. Tag only where the feeling changes. Older models read tags aloud, so strip them there.

- Write Hindi in Devanagari and spell hard names as they are spoken.
- Let punctuation make the pauses; keep `...` for the twist. Pause-tag spam bloats the runtime.
- Generate in one take.
- Commercial use needs a plan that allows it, and no cloning a real person's voice without permission.

## Audio handling
The renderer normalises to -14 LUFS with voice (-20 ambience only). Do not pre-process the MP3 with aggressive silence removal or speed it beyond 1.05x: both clip soft Hindi consonants.

## Timing
`lines.txt`: one caption per line, no tags, same words and order as spoken. `reel.py time` finds the pauses and writes `timing.json`. If it warns that pauses were few, times are estimated: tell the user to watch the sync.

Without voice, use `"captions": [{"text": "...", "t": 0.3, "step": 0.27}]` (`t` = first word, `step` = gap between words).

## Captions
- 4-7 words for mythology, 3-6 for horror, never a lone word on the second line.
- One or two key words inside `*stars*` turn gold.
- Defaults: `caption_y` 0.76 (mythology), 0.815 (horror, to clear the door letter). Move them only if they cover a face or prop. Higher numbers sit lower on screen and above about 0.82 the platform UI starts to hide them.


## Automatic voiceover & background music (default on)
- Generate `voice.mp3` automatically from `lines.txt`:
  `python3 S/reel.py voice lines.txt voice.mp3 --genre <horror|mythology|learning|cartoon>`
  Priority: ElevenLabs API (if `ELEVENLABS_API_KEY` is set) -> free neural `edge-tts` (`hi-IN-MadhurNeural`, `hi-IN-SwaraNeural`, `en-IN-PrabhatNeural`, `en-IN-NeerjaNeural`) -> `gTTS`.
- Set `"audio": "voice.mp3"` and `"timing": "timing.json"` in `reel.json`. Only skip voiceover if the user explicitly asks for a silent/ambience-only reel (add `"silent_ok": true`).
- **Background music (`bgm`):** The renderer automatically adds copyright-free procedural music matching the genre/world (`bgm_horror`, `bgm_mythology`, `bgm_learning`, `bgm_cartoon`) and sidechain-ducks it smoothly underneath the voiceover. Override with `"bgm": "bgm_mythology"`, adjust with `"bgm_level": 0.85`, or disable only on request with `"bgm": false`.
