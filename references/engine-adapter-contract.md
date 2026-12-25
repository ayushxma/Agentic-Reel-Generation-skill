# Visual Engine Adapter Contract

An engine adapter is considered integrated only when it implements this contract and
passes its tests. A mention in documentation or an installed package alone is not an
integration.

## Required interface
Each adapter must:
1. Declare a stable `engine_id`, supported genres/styles, required dependencies and license.
2. Accept a validated scene plan plus an output directory.
3. Produce a deterministic manifest listing every generated file and its scene association.
4. Return a structured result: `status`, `engine_id`, `outputs`, `warnings`, `errors`,
   `duration_seconds`, `width`, `height`.
5. Preserve user assets and never overwrite source files.
6. Support cancellation and report partial outputs on failure.
7. Avoid sending user content to external services without explicit configuration/consent.
8. Record model/provider/version and relevant generation settings.
9. Include a small offline smoke test and one end-to-end sample render.

## Adapter lifecycle
`discover -> validate dependencies -> validate input -> render -> inspect output -> report`

## Integration status
- Bundled: `katha.py` mythology visual world; `reel2d.py` horror visual world.
- Candidate only until implemented/tested: Remotion, Manim, MoviePy.
- FFmpeg is used as a media utility; it is not by itself a story/animation agent.

## Required tests
- Valid scene plan produces an output manifest.
- Missing dependency returns actionable error without crashing the whole studio.
- Invalid scene plan is rejected before expensive generation.
- Render output exists, decodes, and matches requested dimensions.
- Failure preserves prior successful output.
