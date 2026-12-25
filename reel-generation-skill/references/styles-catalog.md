# Style Catalog (Multiple Addictive Looks Per Category)

Every category has **multiple distinct visual styles**. When the user picks a category, name the **default style** clearly and offer the alternatives so every Reel can look fresh, addictive, and tailored.

Preview images are stored compressed inside `assets/style_previews/`.

---

## 1. Horror (`world: "horror"`)

- **Default style:** **`neela`** *(Midnight Paper-Shadow — Current Default)*
- **Preview:** `assets/style_previews/horror_neela_default.jpg`
- **All moods (pick 1 main mood; optionally switch to a 2nd mood for the twist):**
  1. **`neela` (Default)** — Deep indigo moonlit forest/lane, crisp black cut-out silhouettes, warm amber lantern contrast.
  2. **`laal`** — Crimson dread haze, razor-sharp shadows, sudden danger atmosphere (ideal for climax/twist).
  3. **`hara`** — Haunted emerald/swamp mist, eerie cursed glow (ideal for jungle, wells, folklore curses).
  4. **`bhoora`** — Aged sepia/brown memory grain, nostalgic unease (ideal for old letters, childhood ghosts).

---

## 2. Indian Mythology (`world: "mythology"`)

- **Default style:** **`pattachitra`** *(Odisha Folk-Art — Current Default)*
- **Preview:** `assets/style_previews/mythology_pattachitra_default.jpg`
- **Top addictive styles (12 total built in):**
  1. **`pattachitra` (Default)** — Deep crimson, turmeric gold, bold black outlines, lotus border.
  2. **`andheri`** — Dark palace, golden rim lighting, dramatic rays (secrets, curses, temple mysteries).
  3. **`tanjore`** — Rich royal gold, jewel tones, radiant glow (darshan, kings, divine grandeur).
  4. **`pahari`** — Soft Kangra moonlit elegance (Radha-Krishna, serene epics, night scenes).
  5. **`chhaya`** — Backlit Tholu Bommalata leather-puppet glow (wars, asuras, fierce battles).
  6. **`kalighat`** — Bold expressive brush strokes, clean ground (Devi, powerful direct tales).
  7. **`madhubani`** — Cream paper, double-line detailing, fish borders (Sita, weddings, lok-katha).
  8. **`gond`** — Black ground, luminous striped fills (animals, forests, nature myths).
  9. **`warli`** — White minimalist figures on warm mud wall (village tales, festivals).
  10. **`kathputli`** — Theatrical Rajasthani puppet stage (court tales, witty legends).
  11. **`kitaab`** — Vintage comic hatching (epic action, youth-friendly retellings).
  12. **`watercolor`** — Soft pastel wash (childhood, gentle devotional moments).

---

## 3. Learning-based / Educational (`genre: "learning"`, `world: "mythology"`)

- **Default style:** **`kitaab`** *(Vintage Illustrated Comic Explainer — Current Default)*
- **Preview:** `assets/style_previews/learning_kitaab_default.jpg`
- **Style options:**
  1. **`kitaab` (Default)** — Aged cream paper, ink hatching, bold visual hierarchy (science, history, psychology).
  2. **`watercolor`** — Editorial soft wash (calm explainers, mindset, philosophy, nature).
  3. **`warli`** — High-contrast minimal geometric graphics (systems, habits, simple analogies).
  4. **`andheri`** — Dramatic dark-mode mystery explainer (space, deep sea, unsolved history).

---

## 4. Cartoonish / Fun Story (`genre: "cartoon"`, `world: "mythology"`)

- **Default style:** **`kathputli`** *(Rajasthani Puppet Theatre — Current Default)*
- **Preview:** `assets/style_previews/cartoon_kathputli_default.jpg`
- **Style options:**
  1. **`kathputli` (Default)** — Colorful curtains, expressive puppet motion, playful timing.
  2. **`kitaab`** — Bold comic-strip action & visual punchlines.
  3. **`watercolor`** — Warm storybook pastel fables.
  4. **`gond`** — Vibrant black-background folk creatures & animal comedy.

---

## 5. Custom / Other (`genre: "custom"`)

- **Default style:** **`pattachitra`** (bright/storytelling) or **`neela`** (dark/mystery), extended with custom `khud.py` scenes when needed.
