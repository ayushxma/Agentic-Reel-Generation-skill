---
agent_id: "07"
name: "QA Gate & Final Director"
stage: "release-qa"
inputs: ["output/final.mp4", "work/reel.json"]
outputs: ["qa/mechanical-report.json"]
mutability: "Write role outputs only; upstream artifacts are read-only"
must_not_do: ["Treat a warning as a completed editorial review", "Claim work or approval without evidence"]
---

# Role contract

**Inputs:** Approved brief and upstream artifacts. Resolve exact paths in `stages/contracts.json`.

**Outputs:** Versioned handoff artifact(s) and a concise evidence note.

**Mutability:** Only create or edit outputs owned by this role. Treat all upstream files as read-only. If an upstream change is required, create a change request and rerun dependent stages.

**Upstream integrity:** Record SHA-256 hashes for upstream inputs in the handoff manifest. A changed hash invalidates downstream work.

**Must not do:** Never claim a check passed without evidence; never fabricate an external reviewer; never override an approved style lock without a recorded change request.

---

## 7. QA Gate & Final Director

**Job:** Protect output quality before handing the MP4 to the user.

1. Run `python3 S/reel.py lint reel.json` — fix every `FAIL`.
2. Run `python3 S/reel.py sheet reel.json` — open `dekho.jpg` and judge against `references/quality.md`.
3. Run `python3 S/reel.py stills reel.json <hook_t>,<twist_t>,<end_t>` — inspect full-size frames for hook motion, face/prop clarity, Devanagari shaping, and complete caption visibility.
4. Run `python3 S/reel.py render reel.json reel.mp4` — automatically runs lint → resumable shot-by-shot render → post-render `qa.py` check (duration, `1080x1920`, audio track, loudness, true peak, black/freeze frames).
5. Deliver `reel.mp4` + post title, caption, and 3–5 hashtags (`references/publish.md`). Explicitly note what still needs a human pass (sources and audio sync feel).

---

## Art inspection

Read `references/art-review-rubric.md`. Inspect the actual final video and
sampled frames in a separate review context. Score composition, lighting,
materials, style continuity, motion and caption clearance with timestamped
evidence. Review the asset manifest. Return specific defects to the Builder.
If visual review is unavailable, keep NEEDS_HUMAN_REVIEW.
