# Motion & Design Pattern 09: Pastel Scrapbook · Keyword Pills · Persistent Scrubber Tutorial

Pure visual design, UI layout, transition, 3D/depth, and time-space choreography reference for warm scrapbook/pastel UI reels with continuous timeline anchors.

---

## 1. Visual Surfaces & Color Tokens

| Token | Hex / Value | Usage |
| :--- | :--- | :--- |
| **Warm Cream Paper** | `#F6F4EF` | Primary editorial backdrop across main UI instruction beats. |
| **Chapter Pastel Floods** | `#D6684C` (Coral Sunburst) · `#82B8F8` (Sky Blue) · `#8EF0AA` (Mint) · `#F79694` (Blush Rose) · `#B7A6F6` (Lavender) · `#F6C84C` (Mustard Gold) · `#FF9CE3` (Cotton Pink) | Full-bleed high-saturation pastel drops separating major tutorial chapters (`1`, `2`, `3`, `4`, `Final`). |
| **Ink Charcoal** | `#111113` | Oversized geometric step numerals (`1, 2, 3, 4`), bold display sans words, code editor frames. |
| **Ghost Watermark** | `rgba(17, 17, 19, 0.05)` | Oversized uppercase topic word anchored behind the bottom edge. |

---

## 2. Persistent Frame Architecture & Typography

- **Top Breadcrumb Header (`4–7%` Y):** Left side holds an icon badge + colored section pill (`topic pill`); right side holds a compact circular avatar/creator badge.
- **Persistent Bottom Scrubber (`84–92%` Y):** Rounded dark multi-track timeline preview showing color-coded beat blocks + active vertical white playhead synced continuously across every scene.
- **Mixed Sans + Italic Serif Headlines + Pill Highlights:**
  - Alternating geometric heavy sans (`#111113`) and editorial italic serif (`#111113` or `#C4573D`).
  - Active keyword phrases get wrapped dynamically in crisp pastel-colored highlight pills matching the active chapter palette (`width: 0 → 100%` wipe behind text).

---

## 3. Signature Transitions & Micro-UI Modules

1. **Chapter Slam + Wireframe Trail (`1`, `2`, `3`, `4`):** Bold oversized black numeral slams center while floating rounded app icons orbit its edges; `Step 3` expands into a concentric `1px` wireframe number echo trailing off-screen (`24.5s`).
2. **RGB Chromatic Kinetic Text:** Stacked oversized headline letters offset with cyan/magenta RGB split trails during scale-in (`19.5s`).
3. **20-Shape Bouncing Mosaic:** `5 × 4` grid of colorful rounded squares, circles, and half-pills morphing rhythmically in place (`18s`).
4. **3D Glossy Extruded Lettering:** Smooth soft-shaded pastel 3D extruded `"3D"` letters wobbling softly with floating spheres (`21s`).
5. **B-Roll Waterfall + Asset Vortex Swirl:** Staggered diagonal masonry grid of reference thumbnails zooming while `Save -> Saved` badges pop (`27.5s–29.5s`), then spinning inward into a glowing asset vortex around the central AI mark (`33.5s–35.5s`).
6. **Circular Render Dial + 3D Mesh Transformation:** Dark ring percentage counter (`2% → 52% → 99%`) exploding into mint green checkmark circle (`42s–43.5s`); live 3D workspace scene morphing primitive gray cube → glazed donut → falling sprinkles (`52.5s–54.5s`) followed by smooth push-in past studio camera rig (`57s`).
