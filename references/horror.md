# Horror world: reel.json

```json
{"world":"horror","maahaul":"neela","watermark":"@handle",
 "scenes":[{"drishya":"raasta","t":[0,3.4],"kirdaar":"dakiya"},
           {"drishya":"darwaaza","t":[3.4,6.9],"maahaul":"laal"}],
 "captions":[{"text":"डाकिया *मर* *गया* था।","t":0.3,"step":0.26}],
 "ambience":[["goonj",0,6.9,1],["dastak",4.2,null,1]]}
```
With voice, replace `captions` with `"timing"` and `"audio"`.

## Scenes (seconds counted from scene start)
| drishya | What happens | Options | Timed moments | Length |
|---|---|---|---|---|
| `raasta` | walker with lantern before a huge moon | `kirdaar`: `dakiya aurat buzurg` | from 0 | 2.4-4 |
| `darwaaza` | old door, light underneath | `cheez`: `chitthi haath khaali`; `pair`: bool | 0.3 feet, 1.1 letter/fingers, 3.0 feet vanish | 3.3-4 |
| `chitthi` | letter writes itself | `likha` 3 lines (third ≤22 chars), `mohar` 2, `ticket` 1, `haath` bool | 0.3-2.1 writing, 2.5 hand shadow | 3.4-4.2 |
| `khidki` | figure rises outside window | `kirdaar`: `dakiya aurat` | 0.6 head, 1.3 eyes, 2.2 smile | 3.2-4 |
| `jhoola` | empty swing, then occupied | `kirdaar`: `aurat khaali`; `kab` | jolt at `kab`, eyes +0.6 | 3.6-5 |
| `kuaan` | bucket, fingers, head from a well | | 1.5, 2.0, 2.9 | 3.8-4.5 |

Start a scene early enough that its moment lands on the spoken word (eyes at 1.3 means start 1.3 s before the word).

- **maahaul:** `neela` night, `laal` danger, `hara` curse, `bhoora` memory. Keep the second colour for the twist.
- **ambience:** `goonj hawa baarish dhadkan` loop; `dastak ghanti` play once (`null` end). `goonj` and `hawa` are on unless you give a list. A `dhadkan` suits the last seconds. No whooshes or risers.
- **Caption trouble:** `caption_size` 0.115, `caption_y` 0.86 only if they cover the figure (platform UI may overlap there).
- **New scene:** follow `scripts/kuaan.py` in a `khud.py` beside `reel.json`, set `"drishya":"khud:Name"`, check three moments.

Series badges require a series_id and positive part_number. Standalone plans omit label. Watermarks are opt-in.
