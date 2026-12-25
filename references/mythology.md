# Mythology world: reel.json

```json
{"world":"mythology","style":"pattachitra","watermark":"@handle","timing":"timing.json","audio":"voice.mp3",
 "scenes":[{"t":[0,4.2],"jagah":"mandir","camera":"push","chalti":["phool","diye"],
   "kirdaar":[{"naam":"rishi","x":0.3,"baitha":true,"pose":"ashirwad","bole":true},
              {"naam":"raja","x":0.72,"mukh":"baayein","pose":[["khada",0],["namaste",1.2]],"aana":"daayein"}],
   "cheez":[{"naam":"agni","x":0.5,"size":0.9}]}]}
```
Scenes are contiguous. Times inside a scene (`pose`, `kab`) count from its start. Optional: `awaaz_shuru` (voice delay), `"border":false`, `label` (series badge, requires series_id and part_number), `"suraj":false`.

## style (one per reel)
| key | look | suits |
|---|---|---|
| `pattachitra` | Odisha: deep red, bold line, lotus border | anything; Ramayan, Jagannath |
| `madhubani` | Bihar: cream paper, double line | Sita, weddings, folk tales |
| `warli` | white figures on mud wall | village, festival |
| `kalighat` | thick brush, plain ground | Devi |
| `gond` | black ground, striped fills | animals, forest |
| `pahari` | soft colour, moon | Radha-Krishna, night |
| `tanjore` | gold and gems | darshan, kings |
| `kathputli` | puppet stage | court tales, comedy |
| `kitaab` | old comic hatching | battle, children |
| `watercolor` | pastel wash | childhood, gentle |
| `chhaya` | backlit leather puppet | war, asura, night |
| `andheri` | dark palace, gold line | secrets, curses |

A scene may set its own `style` only for a dream or memory. If unsure, sheet the opening scene in three styles and let the user pick.

## Scene values
- **jagah:** `mandir van nadi pahad mahal aakash ashram yuddh`
- **kirdaar naam:** `dev` (Vishnu, Ram, any deva), `devi`, `gwala` (Krishna), `vanar` (Hanuman), `raja rani yoddha rishi asur bhakt stree balak`
- **options:** `x` 0-1 (two: 0.3/0.72; three: 0.2/0.5/0.8 at size 1.05), `size` (1.32 normal, 1.45 solo), `y`, `mukh:"baayein"`, `baitha`, `bole` (mouth moves; or `bole:"name"` with `kaun` on timing lines), `udta`, `id` (needed for two of one type), `aana` (`baayein daayein upar neeche roshni`) with `kab`
- **pose:** `khada namaste ashirwad ishara deta haath_upar bansuri dhanush gada soch kamar` (give `bansuri` and `dhanush` 0.45 clearance)
- **haath:** `kamal chakra trishul gada diya talwar kalash pustak lathi`
- **rang:** `{"twacha","kapda","kapda2","baal"}` hex overrides
- **cheez:** `agni kalash shankh ghanti kamal chakra gada trishul pustak sinhasan naav shivling patthar diya talwar suraj` with `x y size kab peeche`
- **chalti** (max two): `phool diye taare chingaari panchhi baarish bijli kiran`
- **camera:** `push pull left right up down still`, `amount` (0.1; 0.18 strong), `focus:[0.7,0.45]`
- **ambience:** `[[name,start,end|null,level]]` with `ghanti hawa baarish goonj dhadkan dastak`. There is none by default, so always set it when there is no voice.

## Beat to staging
| Beat | Staging |
|---|---|
| Hook | one large character, `push` |
| Dialogue | 0.3 and 0.72, `focus` on speaker |
| Divine appearance | `aakash`, `aana:"roshni"`, `kiran` |
| Battle | `yuddh`, `dhanush`/`gada`, `chingaari` |
| Penance | `pahad`, seated `rishi`, `agni` |
| Curse | `van`, `bijli`, `ishara` |
| Answer | `mandir`, `ashirwad`, `phool` |

## Custom scene
Copy `examples/khud.py` beside `reel.json`, subclass `Scene`, and set `"khud":"khud:ClassName"`. Take colours and line weight from `STYLE` in `scripts/chitra.py`. Check at least three moments with `stills`.
