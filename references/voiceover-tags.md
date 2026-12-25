# Voiceover Emotion Tags (ElevenLabs v3 / v4)

Emotion tags work in **ElevenLabs v3 and v4**. Older models (Multilingual v2, Flash, Turbo) read bracketed tags aloud — strip all tags there and drive pacing strictly with punctuation (`,`, `...`, `।`, `?`, `!`).

## Placement Rules

- Put the tag right before the word where the feeling shifts, in plain English inside square brackets: `[whispers] कुछ आवाज़ें वापस आती हैं...`
- One tag stays active until the next tag. Tag **only** where emotion changes — never tag every single line.
- Describe **how the line is spoken** (tone/delivery), not physical actions. `[smiling]` or `[walking]` do not guide delivery reliably.
- Combine at most two tags when needed: `[sad] [whispers]`.

## Emotion Tag Palette

| Moment / Feel | Tags | Best For |
|---|---|---|
| Opening hook | `[curious]`, `[mysteriously]` | First question, strange observation, instant pull |
| Secret / chill | `[whispers]`, `[softly]` | Horror clues, quiet reveals, intimate moments |
| Conflict / tension | `[dramatically]`, `[tense]`, `[angry]` | 1–2 peak lines only (never shout the whole reel) |
| Warmth / devotion | `[warmly]`, `[softly]` | Mythology, lessons, reassuring conclusions |
| Loss / grief | `[sad]`, `[trembling voice]`, `[sighs]` | Farewells, sacrifices, emotional turns |
| Shock / twist | `[surprised]`, `[gasps]` | The exact instant the truth flips |
| Comedy / playful | `[excited]`, `[playfully]` | Cartoonish setups, clever reversals |
| Elder narrator | `[elderly voice]`, `[slowly]` | Sage, mentor, ancient storyteller |
| Breath / beat | `...` (preferred), `[short pause]` (rare) | Right before the twist; never spam pause tags |

## Voice Quality Checklist

- Write Hindi in **Devanagari** for cleaner pronunciation; spell difficult proper nouns phonetically as spoken.
- Keep natural gaps between sentences so `reel.py time` / `awaaz.py` can lock captions accurately to real pauses.
- Generate the entire voiceover in **one continuous take** so vocal tone and room sound stay seamless.
- Never pre-process the MP3 with aggressive `silenceremove` (`> -45 dB`) or `atempo > 1.05`: both clip soft Hindi consonants.
- Check commercial plan rights before monetising generated voiceovers, and never clone a real person's voice without consent.
