# Expert Critic & Standard Marking Scheme (Mandatory >= 8/10 Gate)

Every Reel must be scored independently by the **Expert Critic / Rating Agent** across **all 6 pillars** on a `0–10` scale before final delivery.

## Hard Regeneration Rule

- **Pass threshold:** **`8.0 / 10` minimum on EVERY pillar** (not just the average — a `9/10` visual cannot hide a `5/10` robotic voiceover!).
- **Below `8.0 / 10`:** Reject that pillar immediately, log the exact defect, fix/regenerate **only** the failing pillar, and re-score (up to 3 rounds). If a constraint prevents reaching `8/10` (e.g., no GPU/native AI audio available), disclose the exact score and reason honestly instead of pretending it passed.

---

## The 6 Scoring Pillars (0–10 Each)

| Pillar | What the Expert Critic Scores | Instant Fail (< 6/10) |
|---|---|---|
| **1. Hook (0–6s)** | Scroll-stop tension, Frame-1 motion, `0.25–0.35s` opening word, open loop, rewatch clue | Static camera, empty Frame 1, late start (`> 0.8s`), or filler (`"hey guys"`, `"did you know"`, `"aaj hum"`) |
| **2. Script & Accuracy** | Full causal spine (zero skipped beats), verified Mythology/Learning facts & source, airtight Horror logic, earned Cartoon punchline, Hook-to-Payoff match | Skipped middle turning point, blended/wrong myth version, invented shloka/chapter, unanswered hook |
| **3. Human Voiceover** | Real human warmth, breath pauses, emotion shifts (whisper, shock, curiosity, confidence), clean Hindi/Hinglish/English pronunciation, natural cadence | Flat/monotone/computerized delivery, mispronounced names, clipped consonants, pause-tag spam |
| **4. Captions & Sync** | Exact word-for-word parity with audio, balanced 1–2 lines, zero orphan words, 1–2 `*gold*` keyword pops, clean Devanagari matras, safe-zone placement | Missing/dropped words, drifted timing, > 2 lines, clipped edges, overlapping face or UI buttons |
| **5. Visuals, Style & Motion** | Cohesive category style (default or user-picked), strong subject focus, scene variety every 3–5s, expressive animation, clean cinema frame | Repeated identical shots, flat/static framing, awkward edge cuts, top-corner badges/pills |
| **6. Audio Mix & BGM** | Genre-matched BGM bed, smooth sidechain ducking under speech, balanced `-14 LUFS` (`-20 LUFS` BGM-only), true peak `<= -1.5 dBFS` | No BGM when expected, music overpowering voice, clipping, harsh noise/hum |

---

## Scorecard Format (Show Before Final Delivery)

```text
Expert Quality Scorecard
- Hook (0–6s):           X.X / 10  [PASS/REGEN] — <1-line reason>
- Script & Accuracy:     X.X / 10  [PASS/REGEN] — <1-line reason>
- Human Voiceover:       X.X / 10  [PASS/REGEN] — <1-line reason>
- Captions & Sync:       X.X / 10  [PASS/REGEN] — <1-line reason>
- Visuals & Motion:      X.X / 10  [PASS/REGEN] — <1-line reason>
- Audio Mix & BGM:       X.X / 10  [PASS/REGEN] — <1-line reason>
Overall Decision: PASS (all >= 8.0) | REGENERATE <pillar(s)>
```

Never inflate a score to skip regeneration. Note transparently that you cannot literally *hear* final audio timbre, so voiceover naturalness scores check the **generation engine, prosody/emotion script, pacing, duration, and loudness metrics**—and always ask the user to confirm how the voice feels by ear.
