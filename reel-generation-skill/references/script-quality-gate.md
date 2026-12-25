# Script Accuracy, Completeness & Anti-Skip Gate (All Genres)

Run this gate **after the Script Writer Agent finishes** and **before generating voiceover (`voice.mp3`) or `reel.json`**. If ANY item fails, rewrite the missing/wrong beat before moving forward.

---

## 1. Universal Anti-Skip Rules (Every Genre)

1. **Full causal spine:** Every scene must connect to the next via **because / therefore / but** (`इसलिए / तब / पर`). If you can delete a sentence and nothing breaks, it's filler; if a reader asks *"wait, how did we get from A to B?"*, a beat was **skipped**.
2. **Hook-to-Payoff contract:** Every specific question, object, or impossibility promised in the first 3 seconds MUST be directly answered or paid off by the ending.
3. **Show the whole turn:** Never rush from Setup straight to Ending in one jump. Every story needs a visible middle turning point.
4. **No half-translated/awkward phrasing:** Read every line aloud in the chosen language (Hindi Devanagari / Hinglish / English). Every sentence must sound natural, spoken, and complete—zero broken grammar or abrupt mid-thought cuts.
5. **Show a concise Beat Audit with the draft:** List the beats (`1..N`) and confirm none were skipped before asking the user to approve.

---

## 2. Indian Mythology — Fact & Completeness Gate

**Most common failure:** Mixing up versions, skipping the crucial middle cause (curse/boon/test), inventing shloka/kand numbers, or turning a rich katha into a rushed 4-line summary.

**Mandatory checks:**
- **Verify facts first (search when available):** Confirm exact names, family ties, boon/curse origin, who actually spoke/acted, and the canonical ending.
- **Version clarity:** State ONE tradition clearly (e.g. *Valmiki Ramayan*, *Ramcharitmanas*, *Mahabharat*, *Shiv Puran*, *Bhagavat Puran*, or *lok-katha*). Never blend two conflicting versions silently without saying *"ek lok-katha ke anusaar"*.
- **Zero invented citations:** Never guess a *kand*, *sarga*, *parva*, or *adhyay* number unless verified.
- **6-Beat Completeness Checklist (target 50–75 s, 130–180 words — reject thin <80-word summaries):**
  1. **Hook (0–3s):** Surprising true tension/question from the katha.
  2. **Sticking Question (3–8s):** Why this matters / what feels impossible.
  3. **Exact Context (8–20s):** Correct characters, setting, and what led to the moment.
  4. **Complete Conflict / Snag (20–40s):** Do NOT skip the boon, curse, misunderstanding, or test that drives the plot.
  5. **Full Resolution / Reveal (40–58s):** Deliver the complete true answer cleanly (zero rushing).
  6. **Verified Source + Real Question (58–72s):** Honest source line + a thoughtful viewer question.

---

## 3. Horror — Logic & Tension Gate

**Most common failure:** Random jumpscares with no setup, broken physical logic, or explaining the ghost at the end (*"वो भूत था"*).

**Mandatory checks (target 15–30 s, 4–6 punchy lines):**
1. **Ordinary Rule:** Concrete, believable everyday detail (`"ताला बाहर से लगा था"`).
2. **Impossible Crack:** One specific clue that breaks that rule.
3. **Escalation / Proof:** Danger moves closer using a **physical object** (never vague adjectives like *"बहुत डरावना"*).
4. **Airtight Twist:** Last line flips the meaning of Line 1 while staying 100% physically consistent with Lines 1–3. **Never explain the twist.**

---

## 4. Learning-based / Educational — Accuracy & Mechanism Gate

**Most common failure:** Clickbait fact stated with no real explanation of *how/why* it works.

**Mandatory checks (target 30–60 s, 80–150 words):**
1. **Verify the core fact & numbers** before writing. Don't simplify so far that it becomes false.
2. **Counter-intuitive Hook:** Real curiosity gap.
3. **Common Wrong Guess:** What most people assume.
4. **Real Mechanism (NEVER skip):** The actual cause-and-effect step with one concrete everyday analogy.
5. **Takeaway + Question:** One sentence viewers remember and want to comment on.

---

## 5. Cartoonish / Fun Story — Comedy Arc Gate

**Most common failure:** Random silly event with no escalation, weak/flat ending, or copied copyrighted TV/anime characters.

**Mandatory checks (target 20–45 s, 50–110 words):**
1. **Playful Problem (0–3s):** Clear exaggerated goal or annoyance.
2. **Escalation (at least 2 beats):** Character tries a clever fix that makes it funnier/worse.
3. **Reversal / Punchline:** Earned twist or payoff (not random nonsense).
4. **Callback Wink:** Ties cleanly back to the opening line.
5. **Original cast only:** Zero copyrighted movie, anime, or TV characters.

---

## 6. Custom Genre — Complete Arc Gate

1. **Goal** → 2. **Obstacle** → 3. **Attempt / Turning Point** → 4. **Earned Payoff** → 5. **Loop Back to Hook**.
Confirm there are zero missing bridges between any two beats before approving the script.

---

## 7. Format Check: One-Shot vs. Part-Wise Series

- **One-Shot:** Deliver the **complete** resolution/twist inside this single Reel. Leave zero unresolved cliffhangers.
- **Part-Wise Series:**
  - **Part 1:** Plant one crisp unanswered object, name, or contradiction in the last 2–3 seconds and cut cleanly on it (`"Agla hissa kal"` or a quiet teaser — never `"like and subscribe"`).
  - **Part 2+:** Run `reel.py history` first to load the previous part's exact names/props/clues. Limit any recap to **1 short line**, then advance the plot immediately.
