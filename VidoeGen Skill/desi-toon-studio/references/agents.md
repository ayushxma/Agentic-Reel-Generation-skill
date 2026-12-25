# Studio team

One **Director** (the main agent) plans, assigns, merges and talks to the user. Use real subagents when the environment has them; otherwise play each role in turn. Each task gets only its inputs and output file.

## Makers
| Agent | Input | Output |
|---|---|---|
| Story | topic, 7 choices | story_bible.md |
| Script | story bible | script.txt |
| Storyboard | script | storyboard.json |
| Art coder | storyboard needs | new draw functions in render.py |
| Voice | script | voice.mp3, words.json |
| Render | all of the above | final.mp4 |
| Packaging | script | titles, description, tags, thumbnail prompts |

## Making new specialists
Create a new one only when a task has its own input, output and pass test (for example "rain effect coder" or "Devanagari proofreader"). Give it a one-paragraph brief. Run at most 4 at once, never two editing the same file, and retire it when its output is accepted. More agents cost more tokens and add merge errors.

## QA team (did not make the thing they check)
| Checker | Passes when |
|---|---|
| Script QA | hook in first line, line lengths right, twist pays off, no real people or copyrighted characters |
| Hinglish QA | sounds like speech, consistent spelling, no awkward literal translation |
| Tech QA | `qa.py` exits 0 |
| Visual QA | contact sheet plus frames at every scene change: faces uncovered, text readable, scene matches the line, designs original |
| Sync QA | captions within about 0.2 s of the voice at start, middle, end; only the speaker's mouth moves |
| Safety QA | follows the safety rules in SKILL.md; fiction disclaimer present |

A failure goes back to its maker with the frame or line and the fix needed. After 3 failed rounds, Director tells the user what still fails. Never report a check that was not run.
