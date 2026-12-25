# Hook Architecture & Retention Rules (0–6s)

Every Reel wins or loses in the first 6 seconds. Use this guide inside the **Hooker Agent** before writing `reel.json` for any genre (**Horror**, **Indian Mythology**, **Learning-based**, **Cartoonish**, or **Custom**).

## Hard Pass Requirements (Hook Debug Gate)

A hook **FAILS** and must be rewritten if ANY of these break:

1. **Instant caption start (`<= 0.5s`, target `0.25–0.35s`):** Never leave Frame 1 silent or empty waiting for words.
2. **Frame-1 motion (no `"camera": "still"`):** Scene 1 MUST have active camera movement (`push`, `pull`, `left`, `right`, `up`, `down`) or animated elements (`chalti`, moving character/prop/light).
3. **Tight Scene 1 (`<= 4.2s`):** Cut to a fresh angle, close-up, or reveal inside the first 4 seconds so the scroll stops.
4. **Visible subject on Frame 1:** Never open on an empty background or black fade-in.
5. **Zero banned filler openers:** Never start with `"hey guys"`, `"did you know"`, `"in this video"`, `"today we"`, `"hello friends"`, `"welcome back"`, `"namaste doston"`, or `"aaj hum"`.
6. **1-line punch:** Opening caption stays **3–7 words** with **1–2 `*gold*` highlight words**.

## Micro-Window Roles

- **0.0–0.5s (Frame 1 Motion):** Start mid-action or on the central character/object with immediate motion, light, or camera push. Zero fade from black, zero logo card, zero greeting.
- **0.5–2.0s (Pattern Interrupt):** Trigger one clear visual or audio shift (`push`, lantern flicker, bell `ghanti`, knock `dastak`, pose switch, prop reveal).
- **2.0–4.0s (Open Loop):** Raise a specific `"wait, why?"` question or impossibility without answering it yet.
- **4.0–6.0s (Stakes & Re-Ground):** Land the contradiction and cut to a new scene angle or character framing.

## 4 Universal Hook Formulas

1. **Strange Act + Stakes:** `[Someone] did [odd, specific physical thing] + [huge consequence or warning].`
2. **Flat Contradiction:** `[Thing] is [impossible/locked/dead], yet [opposite is happening right now].`
3. **Status Mismatch / Wrong Count:** `[Exact ordinary number] + [one impossible extra/missing detail].`
4. **Prohibition / Climax First:** `"Do not [action]"` or freeze right before the climax and hold back the answer.

*Rewatch trigger:* Plant one quiet visual detail in Scene 1 that flips meaning after the ending lands. Do not over-explain the final line — let the viewer connect the dots and replay.

## Rewrite Protocol When a Hook Fails

If `reel.py lint` flags ANY hook issue (late start, static camera, long Scene 1, filler opener, or empty frame):
1. Shorten the opening line to **3–6 punchy words**.
2. Move `"t"` of caption 1 to **`0.25–0.35s`** (and trim leading silence on `voice.mp3` if needed, gently — never clip soft Hindi consonants).
3. Switch Scene 1 `"camera"` to **`"push"`** with `"amount": 0.12–0.16` and cut Scene 1 duration to **`3.0–4.0s`**.
4. Ensure Scene 1 has a clear main character/prop **plus** 1–2 moving particles (`chalti`).
5. Re-run `reel.py lint` until **0 hook warnings** remain.

## Genre Pacing Targets

| Metric | Horror | Indian Mythology | Learning-based | Cartoonish / Fun |
|---|---|---|---|---|
| Typical length | 15–30s (4–6 lines) | 50–75s (130–180 words) | 30–60s (80–150 words) | 20–45s (50–110 words) |
| Scene 1 length | 2.4–3.8s | 3.0–4.2s | 2.6–4.0s | 2.4–3.8s |
| Caption 1 start | 0.2–0.35s | 0.2–0.35s | 0.2–0.35s | 0.2–0.35s |
| Caption length | 3–6 words, 1–2 `*stars*` | 4–7 words, 1–2 `*stars*` | 4–7 words, 1–2 `*stars*` | 3–6 words, 1–2 `*stars*` |
| Ending | Twist reframing Line 1 | Answer + source + viewer question | Takeaway + curiosity question | Punchline + quick loop back |
