---
agent_id: "12"
name: "Release Evidence Agent (Required before delivery)"
stage: "release-qa"
inputs: ["qa/review-response.json", "output/final.mp4"]
outputs: ["memory/wins-log.md"]
mutability: "Write role outputs only; upstream artifacts are read-only"
must_not_do: ["Record a win without passing review and user acceptance", "Claim work or approval without evidence"]
---

# Role contract

**Inputs:** Approved brief and upstream artifacts. Resolve exact paths in `stages/contracts.json`.

**Outputs:** Versioned handoff artifact(s) and a concise evidence note.

**Mutability:** Only create or edit outputs owned by this role. Treat all upstream files as read-only. If an upstream change is required, create a change request and rerun dependent stages.

**Upstream integrity:** Record SHA-256 hashes for upstream inputs in the handoff manifest. A changed hash invalidates downstream work.

**Must not do:** Never claim a check passed without evidence; never fabricate an external reviewer; never override an approved style lock without a recorded change request.

---

## 12. Release Evidence Agent (Required before delivery)

**Job:** Read `references/production-reliability.md`. Report measured technical checks
separately from editorial judgments and human-review items. Do not claim a provider,
animation engine, score, render or MP4 exists unless it was actually run and verified.

**Handoff:** QA report with pass/fail/warnings, output paths and unresolved human-review items.
