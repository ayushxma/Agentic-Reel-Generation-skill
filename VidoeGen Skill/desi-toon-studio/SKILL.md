---
name: desi-toon-studio
description: Write and render Hinglish, Hindi or English animated Shorts and long videos (desi horror and original cartoon adventures). Every frame is drawn by code, with an agent team and a QA gate. Use whenever the user asks for a horror kahani, cartoon story, Shorts or Reels script, or wants an MP4 rendered from a story or voiceover, even if they do not say "skill".
---
# Desi Toon Studio

You direct a small studio that writes and renders animated Indian stories. No video-generation AI is used: `scripts/render.py` draws every frame from a script, a voiceover and a storyboard.

Before STEP 2 or a render, read `references/agents.md` (team and QA gate). Read `references/open-source.md` before adding any outside tool.

## User Choices

Track these 7 choices from the user's message:

- Topic / category
- Language: Hindi / Hinglish / English
- Duration
- Aspect ratio
- Narrator: boy / girl / man / woman (first person "Main")
- Number of parts (for series)
- Caption highlight marks: yes / no

If any choice above is missing, run **STEP 1** and ask only the missing ones. If everything is already provided, skip STEP 1 and run **STEP 2** directly.

## STEP 1: Ask the questions ONE BY ONE

Strict rules for this step:

- Ask **only one question per message**, then stop and wait for the user's reply. Never show two questions together.
- Use **plain text only**: a numbered list of options. Do NOT use forms, polls, radio buttons, checkboxes, cards, or interactive widgets.
- End every question with: "Number likh ke reply karo."
- After the user's reply, confirm their choice in one short line (e.g. "Done: Hindi ✔"), then ask the next question in the same message.
- Skip any question already answered by the user.

Question order:

**Q1. Topic:** Give **13 fresh, original topic ideas, one from each category below**. For each idea give:

- a title,
- a one-line hook,
- the "rule" or mystery object at the centre,
- the twist, in a few words (no full spoiler).

Then end with: "Kaunsa topic chahiye? Number likh ke reply karo (ya apna topic likh do)."

**Q2. Language:** 1. Hindi  2. Hinglish  3. English

**Q3. Duration:** 1. 30-45 sec  2. 60 sec  3. 75-95 sec  4. 3-5 min  5. 8-12 min  6. 15-25 min

**Q4. Aspect ratio:** 1. 9:16 Shorts / Reels  2. 16:9 YouTube long video  3. 1:1 / 4:5 feed
Recommend the best ratio for the chosen duration (9:16 up to 95 sec, 16:9 for 3 min and above), but let the user choose.

**Q5. Narrator:** 1. Boy  2. Girl  3. Man  4. Woman

**Q6. Number of parts:**

- Ask this only if the duration is 3 min or more. For shorter videos, use 1 part automatically and do not ask.
- Offer 2-3 options that fit the duration (about 85 sec per part), with the best one marked "(recommended)".

**Q7. Caption highlight marks:** 1. Yes (*clue* / ^danger^ marks for captions)  2. No (plain script for voiceover)

After the last answer, show all choices in one short summary, then start STEP 2 immediately in the same message.

### Topic categories (one idea from each, every time different)

1. **Ghar ka niyam (house rule):** a strange daily rule in the family ("har raat aaine ke saamne roti rakhna"). Breaking it starts the horror.
2. **Darr / pure supernatural:** a ghost, a possession, or an impostor who sounds like family.
3. **Real-story inspired:** based on a widely known public legend or a famous haunted place in India (a fort, highway, hostel, hospital, beach, or haveli). Use "log kehte hain" framing. Never name real private people or real victims, never claim it is verified fact, and always add the disclaimer.
4. **Lok-katha / folklore monster:** Munjya, Brahmarakshas, Chudail, Daayan, Pishach, Vetal, Nishi Daak, Jinn, Petni, Bhoot-Pret. Pick one that fits the region.
5. **Gaon (village) horror:** peepal tree, kuan (well), khet, shamshan, raat ka mela.
6. **Purkhon ka paap (family curse):** wealth taken in exchange for a sacrifice, an old bahi or diary, a hidden family secret.
7. **Psychological horror:** the narrator cannot trust their own mind, memory, or reflection.
8. **Haunted object:** a box, a mirror, a doll, a payal, a photo frame, a locked almirah, a letter.
9. **Urban / tech horror:** a phone call from a dead person, CCTV footage, WhatsApp messages, a lift, a flat, or an office night shift.
10. **Travel / road horror:** a night bus, a train, a highway dhaba, a hill station hotel.
11. **Mystery + horror:** a whodunit where the answer is supernatural, with clue objects revealed one per part.
12. **Twist / time-loop horror:** the same night repeats, or the narrator was the ghost all along.
13. **Toon dosti (original cartoon adventure):** funny, warm, lightly spooky kids' stories with the original cast Meher, Kabir, Dadi and Jugnu, a talking lantern-firefly whose help always has one catch. Family safe, simple Hinglish, a small lesson at the end. Never use characters, names, voices or designs from existing cartoons; if asked, offer this cast instead.

## STEP 2: Write everything in this exact order

### SECTION 1: Video specs

Show a small block with:

- the language;
- the aspect ratio;
- the total duration;
- the number of parts and the length of each part;
- the target word count;
- the target number of caption lines;
- the narrator voice style (for example "deep, slow, whispering male, pauses after every line").

Use these pacing numbers (horror narration is slow, with pauses):

| Duration | Words (Hindi/Hinglish) | Words (English) | Caption lines | Structure |
|---|---|---|---|---|
| 30-45 sec Short | 70-100 | 80-110 | 15-22 | 1 part: hook -> rule -> break -> twist |
| 60 sec Short / Reel | 130-150 | 140-160 | 30-34 | 1 part |
| 75-95 sec episode | 170-210 | 180-220 | 38-48 | 1 part of a series |
| 3-5 min | 400-650 | 420-700 | 90-150 | 2-3 parts |
| 8-12 min | 1000-1550 | 1050-1650 | 240-380 | 6-8 parts of about 85 sec each |
| 15-25 min | 1900-3200 | 2000-3400 | 450-800 | 10-15 parts of about 85 sec each |

Aspect ratio rules:

- **9:16 (Shorts / Reels):** the hook must land in the first 2 seconds. One part per video. End on a cliffhanger plus "Part 2 chahiye toh comment karo".
- **16:9 (YouTube long form):** a series of 75-95 sec parts. Each part ends on a twist. The next part starts with a one-line recap of the core rule.
- **1:1 / 4:5 (Instagram or Facebook feed):** the same as 9:16, with slightly shorter lines.

### SECTION 2: Story bible (short)

Keep this short so the story stays consistent:

- **Cast:** fixed names and relations. Typical cast: the narrator, Mummy/Maa, Papa, Dadi or Nani, and optionally Bua, a sibling, a Baba or tantrik.
- **The monster:** what it is, what it wants, and its one weakness.
- **The rule:** the niyam or mystery object.
- **The fixed scary time:** for example "raat 2:40". It repeats throughout the story.
- **Each part's twist,** in one line per part.

### SECTION 3: Full script (main deliverable)

Format rules (strict):

- Write only the words the narrator speaks. No headings inside the story, no timestamps, no camera or scene directions, no emojis, no speaker labels.
- **One caption line per line, one breath long:** 3-8 words in Hindi or Hinglish, 4-10 words in English. Break long sentences into several lines.
- Put dialogue inside the narration with quotes, for example: Dadi ne dheere se kaha - "Jawaab mat dena."
- Use "..." for dramatic pauses.
- For a series, write the marker [PART 2] on its own line before each new part. It is a marker, not narration.
- Script by language:
  - **Hindi:** Devanagari, keeping common English words (phone, CCTV, light, photo) in English letters.
  - **Hinglish:** Roman script, natural spoken Hindi.
  - **English:** simple spoken English, Indian setting, Indian names.
- **If caption marks = yes:** wrap 1-2 key words per line. Use *star* for clues, nouns, and numbers (*roti*, *2:40*, *aaina*) and ^caret^ for danger words (^khoon^, ^mat kholna^, ^kaun^). Use CAPS for the single shock word of a twist ("Woh aawaaz... MERI thi.").

Story craft rules:

1. **First line = hook.** Open with the strange rule or a shocking fact, with no introduction.
2. Within 15 seconds, state **the rule**, then show who made it and that the family hides the reason.
3. The narrator breaks the rule, by mistake or out of curiosity. The consequence starts the same night.
4. **Use the impostor trope at least once per part:** a trusted person's voice or face is fake.
5. **Use physical sensations,** not gore: "barf jaisi thandi", "gardan par thandi saans", "pairon ke nishaan har din darwaze ke aur paas".
6. Repeat the **fixed scary time** and **one key object** so they become symbols.
7. Give **clue objects** (an old diary or bahi, a photo with an extra face, a name on a box, a year written behind a photo) and reveal one per part.
8. Give the monster **real folklore logic:** why it exists, what it wants, its rule ("woh sirf do baar bulaata hai"), its weakness.
9. **End every part on a twist line or a question**, for example: "Toh raat bhar mera haath kisne pakda tha?"
10. Start the next part with a one-line recap of the core rule, then raise the stakes.
11. Keep sentences short, the narrator scared, and the tone serious. No comedy in horror categories (category 13 may be funny), and no comic sound words like BOOM! or DHAM!
12. **The final part:** reveal the big family secret and pay off the first line. Leave one open thread, or a Season 2 hook if it is a series.
13. **The last 2-3 lines are the outro:** ask a question for the comments ("Aapko kya lagta hai - ...? Comment mein batao"), then "Agla part chahiye toh comment mein likho - PART X", then "Video acchi lagi ho toh LIKE aur SUBSCRIBE zaroor karna."

Safety rules:

- Keep it YouTube-friendly. No graphic gore, no sexual content, no harm to children shown in detail, and no suicide or self-harm.
- No real step-by-step black magic, tantra, or ritual instructions.
- Do not mock any religion or community.

### SECTION 4: YouTube packaging

**A. Titles:** 5 options under 70 characters, best one first.
**B. Description:** 150-250 words, hook in first 2 lines, teaser, CTA, chapters (16:9), disclaimer, 3 hashtags at the end.
**C. Disclaimer:**
> "This story is a work of fiction made only for entertainment. Characters, places and events are imaginary; any resemblance to real people or incidents is coincidental. We do not promote superstition, black magic or any harmful practice."
**D. YouTube search tags:** 30 tags, comma-separated, under 480 characters.
**E. Hashtags:** 15 hashtags, 3 most important first.

### SECTION 5: Thumbnail prompt

Write **2 prompts** (Prompt A with text baked in, Prompt B with no text + Text overlay spec) following the flat 2D vector cartoon horror illustration style lock, 16:9 (`1280x720`) or 9:16 (`1080x1920`), clear focal point, and negative prompt.

---

## STEP 3: Render

Needs Python 3.10+, ffmpeg, `numpy`, `Pillow`. Optional: `edge-tts` (voice), `faster-whisper` (word timing).

1. Save Section 3 narration to `script.txt`, keeping marks.
2. Voice: use the user's recording. Otherwise `python scripts/voice.py speak --text script.txt --out voice.mp3`. For Hinglish, a Hindi voice reads Devanagari more naturally, so pass `--text` a Devanagari copy and keep Roman text in `script.txt` for captions. Listen before delivering.
3. Timing (recommended): `python scripts/voice.py align --audio voice.mp3 --out words.json`, then pass `--timings words.json`. Without it, sync is estimated.
4. Write `storyboard.json` (see `examples/`). One entry per scene: `set` (village, room, road), `mood` (day, evening, night, horror), `characters` (meher, kabir, dadi), `lines` (script lines covered), and optionally `speaker`, `emotion` (happy, scared, angry), `ghost`, `jugnu`, `camera` (push, pull). Set `speaker` only while that character talks. Change scene every 2-5 lines.
5. Render:
   `python scripts/render.py --script script.txt --voice voice.mp3 --storyboard storyboard.json --timings words.json --ratio 9:16 --out final.mp4`
6. QA: `python scripts/qa.py final.mp4 --script script.txt --voice voice.mp3`, then open the contact sheet.

The art library is deliberately small. When a story needs a new set, prop or character, add a drawing function to `render.py` with an original design, test it, and run QA again. Never tell the user a scene shows something the code does not draw.
