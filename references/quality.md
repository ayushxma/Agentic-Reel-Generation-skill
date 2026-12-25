# Quality gate: judge the stills before rendering

`sheet` shows one still per scene. Use `reel.py stills reel.json 0.3,1.5,...` for the hook and timed moments.

- **Hook:** something is visible and moving in the first second, with words on screen. No empty set.
- **One subject:** the speaker or threat is the biggest thing in frame.
- **Variety:** neighbouring scenes differ in place, framing or cast. Scenes run 3-5 s.
- **Timing:** each scene's key action (hand appears, eyes open) lands with its spoken word.
- **Staging:** talking characters face each other; nothing is cut off at the edges; props do not cross faces.
- **Text:** Hindi matras join correctly; captions cover no face or key prop.
- **Story:** the answer or twist is not visible earlier than it is spoken.

After `render`, the automatic check covers duration, size, audio presence, loudness, peaks, black and frozen frames. It cannot judge meaning, sync or taste, so never report those as verified.
