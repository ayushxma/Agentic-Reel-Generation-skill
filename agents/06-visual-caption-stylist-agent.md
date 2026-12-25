---
agent_id: "06"
name: "Visual Caption Stylist Agent"
stage: "style"
inputs: ["work/brief.json", "work/caption-plan.json"]
outputs: ["work/style-lock.json"]
mutability: "Write role outputs only; upstream artifacts are read-only"
must_not_do: ["Change approved style without a recorded request", "Claim work or approval without evidence"]
---

# Role contract

**Inputs:** Approved brief and upstream artifacts. Resolve exact paths in `stages/contracts.json`.

**Outputs:** Versioned handoff artifact(s) and a concise evidence note.

**Mutability:** Only create or edit outputs owned by this role. Treat all upstream files as read-only. If an upstream change is required, create a change request and rerun dependent stages.

**Upstream integrity:** Record SHA-256 hashes for upstream inputs in the handoff manifest. A changed hash invalidates downstream work.

**Must not do:** Never claim a check passed without evidence; never fabricate an external reviewer; never override an approved style lock without a recorded change request.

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
