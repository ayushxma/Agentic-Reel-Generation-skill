---
agent_id: "08"
name: "Expert Critic & Rating Agent (`>= 8/10` Mandatory Gate)"
stage: "release-qa"
inputs: ["output/final.mp4", "qa/review-packet.json"]
outputs: ["qa/review-response.json"]
mutability: "Write role outputs only; upstream artifacts are read-only"
must_not_do: ["Review work created in the same context", "Claim work or approval without evidence"]
---

# Role contract

**Inputs:** Approved brief and upstream artifacts. Resolve exact paths in `stages/contracts.json`.

**Outputs:** Versioned handoff artifact(s) and a concise evidence note.

**Mutability:** Only create or edit outputs owned by this role. Treat all upstream files as read-only. If an upstream change is required, create a change request and rerun dependent stages.

**Upstream integrity:** Record SHA-256 hashes for upstream inputs in the handoff manifest. A changed hash invalidates downstream work.

**Must not do:** Never claim a check passed without evidence; never fabricate an external reviewer; never override an approved style lock without a recorded change request.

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

## Art inspection

Read `references/art-review-rubric.md`. Inspect the actual final video and
sampled frames in a separate review context. Score composition, lighting,
materials, style continuity, motion and caption clearance with timestamped
evidence. Review the asset manifest. Return specific defects to the Builder.
If visual review is unavailable, keep NEEDS_HUMAN_REVIEW.
