# Schema Templates Only — Do NOT Reuse Stories

The files in this folder (`horror.json`, `mythology.json`, `khud.py`) exist **solely** to show valid JSON field names, scene structure, and custom-scene subclassing syntax for the Python engine.

- **Never** copy, lightly edit, or output the dead-postman (`horror.json`) or Hanuman-sindoor (`mythology.json`) stories when a user asks to `"generate"` a Reel.
- Always invent a **100% original** story, characters, setting, prop/object, hook, and twist for every new request.


## Reliability checks
Run `python3 -m unittest discover -s tests -v` from the skill root before modifying
the renderer. See `UPGRADE_NOTES_v2.md` for the v2 additions and known integration limits.
