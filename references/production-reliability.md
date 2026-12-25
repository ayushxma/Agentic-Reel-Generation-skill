# Production Reliability & Release Gates

## 1. Capability honesty
The current bundled render dispatch is:
- `world: mythology` -> `scripts/katha.py`
- `world: horror` -> `scripts/reel2d.py`

Other genres may use these visual worlds as a style host, but are not independent
render engines. Remotion, Manim and MoviePy are optional integration candidates,
not bundled integrations. Do not promise their features until an adapter is installed,
configured and tested.

## 2. Repeatable project structure
Keep generated work outside the installed skill directory when possible:
```
project/
  reel.json
  script/
  audio/
  assets/
  renders/
  reports/
  series/
    <series_id>/series_bible.json
```
Use relative paths inside a project. Never overwrite a user's source assets.

## 3. Preflight and render
Run from the skill root:
```bash
python3 -m unittest discover -s tests -v
python3 scripts/reel.py doctor
python3 scripts/reel.py lint /path/to/reel.json
python3 scripts/reel.py sheet /path/to/reel.json
python3 scripts/reel.py render /path/to/reel.json /path/to/reel.mp4
python3 scripts/reel.py check /path/to/reel.json /path/to/reel.mp4
```
The dependency doctor is check-only by default. To opt into installing dependencies,
activate a virtual environment first, then run `python3 scripts/reel.py doctor --install`.
Never use `--break-system-packages` or silently mutate a global Python installation.

## 4. Three kinds of QA evidence
**Mechanical checks** can measure file existence, dimensions, duration, audio presence,
loudness, true peak, black frames and frozen frames.

**Agent review** can inspect narrative logic, originality against available archive,
caption wording, continuity, and whether citations support factual claims.

**Human review** remains necessary for emotional voice quality, cultural nuance,
sensitive topics, likeness/publicity rights, platform UI safe zones and final taste.

A generated 8/10 score is not a measurement. For each subjective score, include the
reviewer, rubric, evidence and unresolved concerns. Do not mark a stage as passed
solely because a model assigned a number.

## 5. Failure and recovery
- Preserve the last successful artifact before retrying.
- Retry transient network/provider failures at most twice with backoff.
- Do not retry invalid JSON, missing required assets or rights/safety failures blindly.
- Record provider, model/version, settings, output path and error in `reports/run.json`.
- If a stage fails, report which stages succeeded and which did not; never claim a final
  MP4 exists unless the file was verified.

## 6. Acceptance checklist
- [ ] Unit tests pass.
- [ ] Reel JSON parses and passes lint.
- [ ] Every scene has a valid interval and required visual description.
- [ ] Captions are readable and match the approved spoken transcript.
- [ ] Audio does not truncate the final word.
- [ ] Render decodes and is 1080x1920 unless another format was requested.
- [ ] Audio loudness/peak are checked when audio exists.
- [ ] Research report exists for factual/mythology/educational claims.
- [ ] Rights and attribution review is complete.
- [ ] Final response distinguishes verified output from human-review recommendations.
