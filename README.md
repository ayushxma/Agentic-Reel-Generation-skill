Desi Toon Studio
A code-driven animated video production skill for original Hindi, Hinglish, and English stories. It is designed for YouTube Shorts, Instagram Reels, square/feed videos, and longer story videos.
Important: This project does not generate AI video clips. scripts/render.py draws 2D cartoon frames with Python/Pillow and combines them with audio using FFmpeg. AI-assisted writing and optional online speech services are separate parts of the workflow.

What is included
VidoeGen Skill/
├── desi-toon-studio/
│   ├── SKILL.md
│   ├── references/
│   │   ├── agents.md
│   │   └── open-source.md
│   ├── scripts/
│   │   ├── render.py
│   │   ├── voice.py
│   │   └── qa.py
│   ├── example/
│   │   ├── README.md
│   │   ├── catalog.json
│   │   ├── scripts/
│   │   └── voiceover_only/
│   └── desi-toon-studio.zip
└── desi_toon_demo.mp4
Main files
File	Purpose
SKILL.md	Main instructions: gathers creative choices, writes the story/script, prepares packaging and guides rendering.
references/agents.md	Defines the studio roles (story, script, storyboard, art, voice, render, packaging) and independent QA checks.
references/open-source.md	Notes optional open-source tools and licensing/usage considerations.
scripts/voice.py	Generates speech with edge-tts and can obtain word timestamps with faster-whisper.
scripts/render.py	Draws animated scenes, characters and captions; mixes voice and generated ambience; exports MP4.
scripts/qa.py	Checks technical video properties and creates a contact sheet for visual review.
example/scripts/	Ten complete example production scripts.
example/voiceover_only/	Clean narration text for voice generation.
example/catalog.json	Structured catalogue of the ten sample stories.
desi_toon_demo.mp4	Demonstration video included in the outer ZIP.
How it works
The intended workflow is:
1. Choose the project settings. Select topic, language, duration, aspect ratio, narrator, number of parts (for longer videos), and caption highlighting.
2. Develop the story. The skill prepares video specifications, a short story bible, narration, YouTube metadata, and thumbnail prompts.
3. Prepare the voiceover. Use a supplied recording or generate speech with Edge TTS. Optionally align words to the recording with faster-whisper.
4. Create the storyboard. storyboard.json maps script lines to scenes, backgrounds, moods, characters, expressions, and optional effects.
5. Render the animation. render.py reads the script, audio and storyboard, draws each frame, displays timed captions, creates procedural ambience, mixes audio, and encodes the MP4.
6. Run quality checks. qa.py checks the exported file and generates a contact sheet. A person should still inspect the contact sheet and listen to the video before publishing.
Pipeline overview
Topic and preferences
        |
        v
Story bible and narration script
        |
        +--------------------+
        |                    |
        v                    v
Voiceover audio         Storyboard JSON
        |                    |
        v                    |
Optional word alignment      |
        |                    |
        +---------+----------+
                  |
                  v
       Python/Pillow frame renderer
                  |
                  v
       FFmpeg video and audio export
                  |
                  v
        Automated technical QA
                  |
                  v
      Human visual/audio review
                  |
                  v
             Final MP4
Technology used
- Python 3.10+ — runs the scripts and coordinates rendering.
- NumPy — audio arrays and numerical operations.
- Pillow — draws backgrounds, characters, effects and captions.
- FFmpeg / ffprobe — decodes audio, mixes tracks, encodes MP4, and inspects the output.
- Edge TTS (optional) — generates speech using Microsoft's online text-to-speech service.
- faster-whisper (optional) — estimates word-level timestamps from audio for caption alignment.
The renderer uses a 48 kHz audio processing rate and defaults to 24 frames per second. Supported output ratios are 9:16, 16:9, 1:1, and 4:5.
Installation
Install Python 3.10 or newer and make sure ffmpeg and ffprobe are available on your system PATH.

Install the core Python dependencies:
python -m pip install numpy Pillow
For generated voiceovers and word alignment, install the optional packages:
python -m pip install edge-tts faster-whisper
Check that FFmpeg is available:
ffmpeg -version
ffprobe -version
Some systems also need a font with Devanagari support (for example, Noto Sans Devanagari). The renderer checks for a usable font. Devanagari caption rendering also requires Pillow's RAQM support; otherwise use Roman Hinglish captions or install a Pillow build with RAQM enabled.
Basic usage
Run commands from the desi-toon-studio directory.
1. Prepare the narration
Save the spoken lines in script.txt, one caption line per line. Keep [PART 2]-style markers on separate lines when needed; they are not spoken.

Generate a Hindi voice:
python scripts/voice.py speak \
  --text script.txt \
  --voice hi-IN-MadhurNeural \
  --out voice.mp3
The voice script also supports voices such as hi-IN-SwaraNeural. Voice generation uses an online Microsoft service, so it requires an internet connection and is subject to that service's terms and availability.
2. Optionally align the words
python scripts/voice.py align \
  --audio voice.mp3 \
  --out words.json
This uses faster-whisper. The model may need to be downloaded the first time. Word alignment is optional; without a timings file, the renderer estimates caption timing across the voiceover.
3. Create a storyboard
Create storyboard.json with a non-empty scenes array. Each scene must include:
- set: one of village, room, or road
- mood: one of day, evening, night, or horror
- characters: names from the renderer's supported cast (meher, kabir, dadi)
- lines: number of script lines covered by that scene (must be greater than zero)
Optional scene properties include speaker, emotion (happy, scared, angry), ghost, jugnu, camera (push or pull), and seed.

Example:
{
  "scenes": [
    {
      "set": "room",
      "mood": "night",
      "characters": ["meher"],
      "lines": 3,
      "speaker": null,
      "emotion": "scared",
      "ghost": true,
      "camera": "push"
    },
    {
      "set": "village",
      "mood": "horror",
      "characters": ["kabir", "dadi"],
      "lines": 4,
      "speaker": "dadi",
      "emotion": "scared",
      "jugnu": true
    }
  ]
}
The lines values across all scenes must add up to the number of spoken script lines (blank lines and [PART n] markers are ignored). The speaker should only be set when that character is speaking; narration should generally use null.

Renderer limitation: The current drawing library is deliberately small. It supports a limited cast, three background sets and four moods. A storyboard description does not automatically create arbitrary objects, locations, camera shots or realistic actions. New visual elements require new drawing code in render.py.
4. Render the MP4
Vertical video:
python scripts/render.py \
  --script script.txt \
  --voice voice.mp3 \
  --storyboard storyboard.json \
  --ratio 9:16 \
  --out final.mp4
With word timings:
python scripts/render.py \
  --script script.txt \
  --voice voice.mp3 \
  --storyboard storyboard.json \
  --timings words.json \
  --ratio 9:16 \
  --fps 24 \
  --out final.mp4
Other supported ratios: 16:9, 1:1, and 4:5.
5. Run quality checks
python scripts/qa.py final.mp4 \
  --script script.txt \
  --voice voice.mp3 \
  --sheet qa_sheet.jpg
The QA script checks:
- output dimensions against its supported resolutions;
- presence of an audio stream;
- video duration against the voiceover duration;
- detected black frames and frozen sections;
- integrated loudness and true peak, when FFmpeg reports them;
- maximum words per non-empty script line.
It also creates a contact sheet (qa_sheet.jpg) for visual review and exits with status 0 when all coded checks pass, otherwise 1.

A passing automated check is not proof that the story, animation, captions, pronunciation, scene continuity or final mix are good. Watch the complete video and inspect the contact sheet before publishing.
Current capabilities and limitations
What it can do
- Produce original short-form story scripts and structured production plans.
- Create simple, stylised 2D cartoon scenes from code.
- Animate supported character movement and expressions.
- Display timed captions with clue/danger/shock highlighting.
- Generate simple procedural background music/ambience and impact stings.
- Mix narration and background audio with ducking and loudness normalisation.
- Export MP4 files in four aspect ratios.
- Run repeatable technical checks and create a visual contact sheet.
What it does not currently do
- Generate photorealistic or generative-AI video footage.
- Automatically draw every object or visual described in a script.
- Provide a large character library, detailed rigging, complex choreography, or full lip-sync. Character mouth movement is currently driven by voice loudness, not phoneme-level mouth shapes.
- Guarantee perfect word-to-caption alignment. Whisper alignment is mapped to script words by position, so edits or transcription differences can cause drift.
- Replace human review of the story, audio, artwork, captions or export.
Project safety and originality
The skill's story guidance calls for fictional, YouTube-friendly content: avoid graphic gore, sexual content, detailed harm to children, suicide/self-harm, actionable harmful rituals, and mockery of religions or communities. Use original character designs and do not copy protected cartoon characters, voices, or designs. Add the fiction disclaimer for stories inspired by legends or real places.
Notes before publishing or monetising
- Check the current terms for Edge TTS and any voice service before commercial use.
- Check licences and terms for all fonts, music, sound assets, libraries and external tools added to the project.
- The included open-source reference is a research note, not proof that every listed project has been installed, audited or approved.
- Do not claim a QA check passed unless it was actually run.
Included example pack
The example folder contains ten Hinglish horror concepts and production scripts, with separate narration-only text files and a JSON catalogue. Its own example/README.md lists the story titles and estimated durations.
Troubleshooting
- ffmpeg or ffprobe not found: install FFmpeg and add its executable directory to PATH.
- Missing Python module: install the core dependencies with python -m pip install numpy Pillow.
- Voice command fails: install edge-tts, check internet access, and verify the selected voice name.
- Alignment command fails: install faster-whisper; check model availability and system resources.
- Devanagari appears broken: use a Pillow build with RAQM support and install a Devanagari font; otherwise use Roman Hinglish captions.
- Storyboard validation fails: check the exact set/mood/cast names and make sure scene lines totals match the script's spoken lines.
- No audio or duration mismatch: verify the supplied voice file plays correctly and that FFmpeg can decode it.
- QA fails: inspect the JSON checks and contact sheet, correct the source issue, render again, and rerun QA.
Project: Desi Toon Studio
Primary entry point: SKILL.md
Renderer: scripts/render.py
Voice tools: scripts/voice.py
Quality gate: scripts/qa.py
