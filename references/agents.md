# Agent directory

The authoritative role contracts live in `agents/`. Each file declares inputs, outputs, mutability, upstream hash expectations, and prohibited actions.

| ID | Role | Contract |
|---:|---|---|
| 00 | Intake & Genre Router Agent | [`agents/00-intake-genre-router-agent.md`](../agents/00-intake-genre-router-agent.md) |
| 01 | Script Writer Agent | [`agents/01-script-writer-agent.md`](../agents/01-script-writer-agent.md) |
| 02 | Hooker Agent (Retention Specialist) | [`agents/02-hooker-agent-retention-specialist.md`](../agents/02-hooker-agent-retention-specialist.md) |
| 03 | Addictive Voiceover Agent | [`agents/03-addictive-voiceover-agent.md`](../agents/03-addictive-voiceover-agent.md) |
| 04 | Caption Writer Agent | [`agents/04-caption-writer-agent.md`](../agents/04-caption-writer-agent.md) |
| 05 | Voice–Caption Aligner & Comparator Agent | [`agents/05-voice-caption-aligner-comparator-agent.md`](../agents/05-voice-caption-aligner-comparator-agent.md) |
| 06 | Visual Caption Stylist Agent | [`agents/06-visual-caption-stylist-agent.md`](../agents/06-visual-caption-stylist-agent.md) |
| 07 | QA Gate & Final Director | [`agents/07-qa-gate-final-director.md`](../agents/07-qa-gate-final-director.md) |
| 08 | Expert Critic & Rating Agent (`>= 8/10` Mandatory Gate) | [`agents/08-expert-critic.md`](../agents/08-expert-critic.md) |
| 09 | Frame Asset Generation Team (On-Demand Art Department) | [`agents/09-frame-assets.md`](../agents/09-frame-assets.md) |
| 10 | Open-Source Animation, Editing & Camera Director | [`agents/10-animation-editing.md`](../agents/10-animation-editing.md) |
| 11 | Research & Continuity Agent (Required when factual or episodic) | [`agents/11-research-continuity.md`](../agents/11-research-continuity.md) |
| 12 | Release Evidence Agent (Required before delivery) | [`agents/12-release-evidence.md`](../agents/12-release-evidence.md) |

Shared handoff rules: `stages/contracts.json` and `scripts/handoff.py`.
