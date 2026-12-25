# Open-Source Animation, Editing & Camera-Angle Engines

Do **not** loop the same built-in `katha.py` / `reel2d.py` template, camera move, or copied frames across Reels. Pick the right open-source layer for each Reel and rotate shot grammar dynamically.

---

## 1. Animation Layer (Break the Template Loop)

| Engine | Repo | License | Best For |
|---|---|---|---|
| **Remotion** | `https://github.com/remotion-dev/remotion` | Free for individuals & teams up to 3 (company license above that) | Smooth React/Canvas/SVG motion graphics, spring physics, kinetic typography, parallax layers, custom camera paths, crisp transitions |
| **Manim Community Edition** | `https://github.com/ManimCommunity/manim` | MIT (free for any use) | Learning-based/educational Reels, diagrams, scientific mechanisms, smooth geometric transforms |
| **Bundled `katha.py` / `reel2d.py`** | Local | Included | Fast zero-dependency fallback **only when paired with fresh custom `khud.py` scenes** and rotated styles/cameras |

**Rule:** When the runtime has Node/Remotion or Python/Manim available, prefer them (or hybridize them with generated frame assets) whenever a Reel needs dynamic non-repeating animation beyond the built-in cast silhouettes.

---

## 2. Video Editing, Camera Angle & Compositing Layer

| Tool | Repo | License | What It Handles |
|---|---|---|---|
| **MoviePy (v2)** | `https://github.com/zulko/moviepy` | MIT | Subclipping, multi-layer compositing, dynamic Ken Burns pan/zoom, animated masks, speed ramps, smooth transitions |
| **FFmpeg** | Local CLI | LGPL/GPL | Dynamic `zoompan` camera angles, `xfade` transitions, color grading (`eq`, curves), audio sidechain ducking (`sidechaincompress`), final H.264/AAC export |

---

## 3. Mandatory Camera-Angle & Shot Variety Rules (Zero Copied Frames)

Never repeat the same framing or camera move on two consecutive shots:

1. **Rotate shot scale** every 3–4 seconds:
   - *Extreme Wide Establishing* → *Medium Two-Shot* → *Close-Up (face/eyes)* → *Insert Detail (key prop/hand)* → *Low-Angle Hero* / *Overhead Tension*
2. **Rotate camera motion** (never two `push` shots in a row):
   - Alternate `push`, `pull`, `pan left`, `pan right`, `tilt up`, `tilt down`, or subtle parallax drift.
3. **Zero static copied frames:** Every shot must introduce a **new background angle, new prop state, new character pose, or new lighting mood**.
4. **Re-call the Frame Asset Generation Team** (`references/frame-assets-team.md`) immediately if any shot would otherwise reuse an older frame!
