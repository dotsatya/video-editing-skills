# Halftone Newspaper Collage · Split-Word Z-Depth · Dual-Tone Editorial Motion

A high-energy, tactile **zine / newsprint collage** visual system pairing coarse monochrome halftone cutouts with oversized all-caps grotesque typography, crimson italic serif accents, and bold crimson brick climax backdrops.

---

## 1. Visual Surfaces & Color Tokens

| Token | Hex / Value | Usage |
| :--- | :--- | :--- |
| **Paper Canvas** | `#F2EFE9` / `#EAE6DF` | Primary backdrop; off-white newsprint with diagonal halftone dot grid + subtle crumpled ink wash (`#B8B5AE` / `#8C8982`). |
| **Crimson Brick Climax** | `#B71C1C` / `#C62828` | High-stakes / climax backdrop; textured brick wall with dark mortar shadows (`#5C0B0B`) and floating white/red paper flecks. |
| **Ink Black** | `#111113` | Primary ultra-heavy display words, halftone ink shadows, and bottom subtitle pill background. |
| **Editorial Crimson** | `#E11D2E` | High-emphasis display words, oversized italic serif contrast word, and active spoken word inside the subtitle pill. |
| **Sticker White** | `#FFFFFF` | Thick die-cut sticker border (`8–12px`) around all cutouts, climax display text on red brick, and default subtitle text. |

---

## 2. Typography & 3-Tier Hierarchy

1. **Tier 1 — Ultra-Heavy Display (`900` Black, All-Caps):**
   - **Font Archetype:** *Montserrat Black*, *Inter Black*, *Anton*, or *Gotham Ultra*.
   - **Styling:** Tight tracking (`-0.02em`), tight leading (`0.88–0.95`), massive scale spanning `75–90%` of frame width (or `45–50%` when paired beside a bust cutout).
   - **Color Alternation:** First/top word in **Ink Black** (`#111113`), second/punchline word in **Editorial Crimson** (`#E11D2E`) — or **Ink Black** over **Sticker White** (`#FFFFFF`) on the Crimson Brick backdrop.

2. **Tier 2 — Oversized Italic Serif Contrast Accent:**
   - **Font Archetype:** *Playfair Display Italic*, *Cormorant Garamond Italic*, or *Bodoni Moda Italic*.
   - **Styling:** `1.4x–1.7x` larger than surrounding sans-serif lines, **Editorial Crimson** (`#E11D2E`), intentionally overlapping the baseline/descenders of the heavy sans-serif lines above and below for editorial magazine tension.

3. **Tier 3 — Karaoke Subtitle Pill Bar:**
   - **Container:** Centered near bottom safe-zone (`bottom: 6–8%`), solid `#111113` rectangle/pill (`padding: 8px 18px`), subtle ambient drop shadow (`0 6px 18px rgba(0,0,0,0.35)`).
   - **Text:** Medium/Bold sans-serif (`#FFFFFF`), with the **active/key word** highlighted in **Editorial Crimson** (`#E11D2E`) — one highlighted word per phrase.

---

## 3. Cutout & Texture Treatments

### A. Monochrome Halftone Portrait Cutouts
- Convert subject photo to high-contrast grayscale (crushed blacks `#111113`, paper whites `#F2EFE9`) with a **coarse Ben-Day / halftone dot screen** (`4–8px` dot pitch at `45°` angle) visible across midtones and shadows.
- Wrap silhouette in a **thick white die-cut sticker outline** (`8–12px` `#FFFFFF`) + soft drop shadow (`0 12px 28px rgba(0,0,0,0.28)`).
- **Framing variants:**
  - *Waist-up / Bust:* Anchored flush to bottom-left or bottom-right corner (`35–48%` width).
  - *Floating Sticker Head:* Circular/contour-cropped head floating right-of-center (`~35%` width) with `2–5°` playful tilt.

### B. Full-Color Hero Prop Cutouts
- Keep key object/trophy cutouts in **full color** (preserving metallic/neon contrast against the monochrome newsprint), also wrapped in the **thick white die-cut sticker outline** + drop shadow, tilted `±4°–8°`.

---

## 4. Five Core Layout Archetypes

1. **Split-Word Z-Depth Sandwich:**
   - *Back layer:* Massive all-caps Ink Black word spanning full width.
   - *Mid/Front layer:* Tilted full-color hero prop sticker centered directly over the middle letters of the word, splitting it visually while staying readable.
   - *Lower third:* Secondary all-caps Editorial Crimson line + centered dark subtitle pill.
2. **Asymmetric Lower-Left Bust + Open Newsprint:**
   - Halftone bust anchored bottom-left (`~40%` width), leaving `60%` open textured paper on the right for breathing room or beat-synced element entrances.
3. **Two-Line Stacked Display + Overlapping Bust:**
   - Halftone bust anchored bottom-left; massive 2-line stacked display (`LINE 1` Ink Black over `LINE 2` Editorial Crimson) top-right, with the bust's silhouette slightly overlapping the left edge of `LINE 2` for tactile collage depth.
4. **Mixed-Type Lockup + Floating Sticker Head:**
   - Left `60%`: 3-row typographic stack (`HEAVY SANS` → oversized `Red Italic Serif` → `HEAVY SANS`).
   - Right `40%`: Floating halftone sticker head cutout with thick white border.
5. **Crimson Brick Climax + Dual-Tone Name:**
   - Full-bleed textured red brick backdrop (`#B71C1C`) with drifting white paper flecks; left `50%` holds 2-line `INK BLACK` + `WHITE` massive name, right `50%` holds waist-up halftone cutout, anchored by the bottom-center dark subtitle pill.

---

## 5. Motion & Pacing Choreography

- **Cut cadence:** Rapid narrative beats every `1.2–2.5 s`, synced to spoken emphasis words (highlighted in red in the subtitle pill).
- **Entrances:**
  - Sticker cutouts & props pop in with crisp spring/overshoot scale (`0.85 → 1.03 → 1.0` in `0.18–0.25 s`) or slide up from the bottom edge.
  - Display typography slams in line-by-line (`translateY` + subtle scale settle) or reveals behind the prop.
- **Perpetual micro-motion:** Subtle `±1.5°` poster-wiggle / stop-motion jitter (`6–8 fps` stepped wiggle or smooth slow drift) on sticker cutouts + slow drifting halftone/brick texture or floating paper flecks so no frame is ever dead still.
- **Transitions:** Hard paper-cut swaps or rapid directional whip-slides (`0.12–0.18 s`) paired with soft paper-whoosh / stamp-thud SFX.
