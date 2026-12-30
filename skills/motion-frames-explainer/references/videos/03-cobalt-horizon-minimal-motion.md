# Motion & Design Pattern 03: Horizon Glow · Eclipse Morphs · Minimal Tech Launch

Pure visual design, UI layout, transition, 3D/depth, and time-space choreography reference for minimal light/dark tech spots and SaaS launch motion.

---

## 1. Visual Surfaces & Color Tokens

| Token | Hex / Value | Usage |
| :--- | :--- | :--- |
| **Studio Pitch Void** | `#050507` / `#0A0B10` | Deep dark studio backdrop with subtle bottom atmospheric cobalt glow (`radial-gradient(ellipse at 50% 110%, rgba(37, 99, 235, 0.42), transparent 65%)`). |
| **Airy Lavender Studio** | `#F4F4FB` / `#EAE8F9` | Light-mode minimal canvas with subtle radial center vignette and soft ambient shadows. |
| **Cool Paper Opener** | `#F4F5F7` | Clean matte studio white-gray for calm opening typography before a chromatic sweep. |
| **Electric Cobalt / Azure** | `#0038FF` / `#2563EB` / `#38BDF8` | Primary CTA pill fills, radial ocean horizon wipe, glowing edge auras on output cards. |
| **Neon Confirm Green** | `#22C55E` / `#4ADE80` | Glowing completion checkmark inside morphing buttons. |
| **Aurora Mesh Glow** | `#6366F1` / `#EC4899` / `#38BDF8` | Blurred animated mesh gradient glowing softly behind frosted device silhouettes. |

---

## 2. Typography & Layering

- **Display & UI Sans:** Clean geometric grotesk (*SF Pro Display*, *Inter*, *Plus Jakarta Sans*), tracking `-0.025em`, medium/semibold weight (`500–600`).
- **Word-by-Word Focal Blur Reveal:** Words appear sequentially with `opacity: 0 → 1`, `filter: blur(8px) → blur(0px)`, and subtle `scale(0.95 → 1.0)` over `0.25–0.35s`.
- **Two-Tone Highlight Words:** Core action or brand words switch seamlessly to a cool cobalt-to-periwinkle horizontal gradient (`linear-gradient(90deg, #60A5FA, #818CF8)`).
- **Legal / Micro-Copy Footer:** Centered `9–10px` muted gray (`rgba(255,255,255,0.42)`) locked inside bottom safe margin during product hero frames.

---

## 3. Core Archetypes & Micro-Details

### A. Lunar Eclipse Dome-to-Search-Bar Morph
1. **Horizon Rise:** A pitch-black circular dome outlined by a razor-thin luminous white-blue rim rises from the bottom horizon glow (`y: +40% → +12%`).
2. **Flatten to Pill:** Dome radius relaxes into a wide floating dark search pill (`border: 1px solid rgba(255,255,255,0.35)`, soft white-blue outer glow).
3. **Camera Pan on Type:** As prompt text types inside the pill, the camera pans smoothly rightward following the cursor toward the circular electric-blue `↑` submit button.
4. **Circular Iris Output Morph:** Clicking submit triggers a circular iris mask expanding directly from the right end of the pill (`circle(0%) → rounded-square`), glowing with `#38BDF8` perimeter aura, then pushing full-bleed into the generated landscape with a centered frosted glass pill (`backdrop-filter: blur(16px)`).

### B. Chromatic Split Emblem & Frosted Call Silhouette
- Floating 4-point star emblem enters with subtle RGB chromatic aberration split (`red/cyan ±3px offset`) before snapping sharp.
- Dark frosted device outline slides upward from bottom center with two tactile bottom pills: dark `Hold` (`#262629`) and coral `End` (`#E8453C`), pulsing with an internal blurred aurora light mesh and minimal centered voice-caption transcript underneath.
- **Voice-Wave Slide-Out:** 4-bar animated audio icon slides left while crisp horizontal typography unmasks to the right.

### C. Curved Horizon Wipe · Action Button Morph · Spark Counter
1. **Globe + Floating Avatar Pins:** Rotating 3D blue globe with soft sky backdrop; curved white-bordered avatar pins pop along continents (`scale: 0 → 1.08 → 1.0`, `stagger: 0.08s`).
2. **Curved Horizon Wipe:** Deep cobalt circular arc sweeps edge-to-edge across the viewport (`0.4s`), revealing a glowing 4-point mark that splits into icon + wordmark.
3. **Button to Progress to Checkmark:** Clean white payment/action card (`0px → 16px` margin) featuring a full-width electric-blue pill button → rotates `270°` circular loading spinner → draws glowing neon-green SVG checkmark (`stroke-dashoffset → 0`).
4. **Laser-Spark Metric Odometer:** Dark navy stage (`#03071E`) displays centered tabular metric (`306.53 $`) while neon colored light streaks (`green`, `red`, `violet`, `gold`) zip radially around the numerals.

### D. 2x2 Mode Tile Selector + Dark Vortex Portal
- Light-mode floating search capsule expands into an itinerary card while shifting smoothly to a 2x2 icon grid (`Text | Image | Code | Voice`) where each tile scales (`1.04x`) and lights its gradient border sequentially on beat.
- Sudden dark vortex transition: glowing cyan-magenta plasma ring with orbiting light particles (`Thinking`) erupts into a central starburst (`Ready`) and snaps back to crisp light-mode end-card typography.
