# Reel Generation Skill 3.2

Maintained by Ayush Maurya.

This personal revision brings policy settings into the main workflow. The original
renderers support mythology and horror. Other genres can be planned using these
visual worlds where appropriate.

## Start

Run commands from the skill folder. Create the output and work directories in your project workspace as needed.

    python3 scripts/reel.py doctor
    python3 scripts/reel.py lint work/reel.json
    python3 scripts/reel.py sheet work/reel.json
    python3 scripts/reel.py render work/reel.json output/final.mp4

New plans need nonempty open_loop, closing_beat and rewatch_trigger strings.
Set style_lock in the plan to the path of an approved JSON file. Paths in the
plan are resolved relative to the plan directory. The lock must contain the
fields listed in config/style_lock.json, and the plan must match them.
For old plans, --legacy on lint or render restores warning mode for story notes
and permits a missing style lock. An explicitly supplied lock is still checked.

To record a change, provide style_change_requests in the plan as a path to a
JSONL file. Each approved entry needs field, old_value, new_value, status set to
approved and approved_by. Keep the approved lock and the change record together.

## Independent review and archiving

After rendering and user acceptance, create a packet in a fresh directory.

    python3 qa/fresh_qa_runner.py output/final.mp4 --spec work/reel.json --out qa/review

Give the packet to a reviewer in a separate context. The reviewer completes
review-response.template.json and saves it as review-response.json. Each gate
needs PASS and concrete evidence. The reviewer identifies themselves, confirms
independence, supplies all pillar scores and sets overall to PASS only when
warranted. The minimum score is configured in config/quality.json.

    python3 scripts/reel.py archive work/reel.json --title "Reel title" --review-packet qa/review --review-response qa/review/review-response.json

Archiving checks the plan against the packet, runs mechanical video checks and
records the review in memory/wins-log.md. A human must still confirm that the
review was independent and that the evidence refers to the intended video.

## Settings and limits

Edit config/audio.json, captions.json, quality.json and safe_zone.json for
packaged defaults. Caption timing is estimated from audio pauses. Inspect the
render for Hindi shaping, readability, motion and sound. The character count
setting is optional and is not a substitute for measuring rendered text width.

The stage contracts describe ownership. They do not automatically run agents.
External voice providers and independent reviewers require their own setup.
No view counts or engagement results are generated automatically.

See RELEASE_NOTES_3_1.md for changes and limitations. Original terms and credits
are in THIRD_PARTY_NOTICE.txt. Font terms are in scripts/fonts/OFL.txt.

## Personal branding

Watermarks are opt-in. Set watermark to your handle in a reel plan when
requested. The default in config/branding.json is empty. Ayush Maurya remains
credited as revision maintainer.
Original credits remain in THIRD_PARTY_NOTICE.txt.

Use examples/style-lock.template.json as a starting point for an approved lock.
The schemas/ folder contains reference schemas for the plan and lock.
The CLI checks selected required fields and style consistency directly.

To record a pending change, use scripts/style_request.py with a project JSONL
path and the --field, --old, --new, --reason and --requested-by options.
A reviewer can record approval with status approved and approved_by.

## Blender backend

Use `python3 scripts/reel.py blender-doctor` to locate Blender. Add
`--backend blender` to the sheet, stills or render command. Export an editable
scene with `python3 scripts/reel.py blender-assets work/reel.json --blend work/scene.blend`.

See [Blender workflow](references/blender-workflow.md) for scene settings,
limitations and licensing.

## Series continuity

See `references/series-workflow.md` for per-series bibles, episode history and
opt-in watermarks.
