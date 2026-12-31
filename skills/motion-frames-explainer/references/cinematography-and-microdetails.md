# Cinematography, Lighting, Facial Expressions & Micro-Detail Blueprint

For the two saved premium looks read [14 · Ink and ivory](videos/14-ink-and-ivory.md) and [10 · Obsidian grid](videos/10-obsidian-blueprint-code-reel.md). Use 14 for the primary premium look and 10 for the technical variation. Their measured placements override generic caption bands. Verify the delivery overlay before finalizing. Distinguish foreground panel motion from camera movement.

Use this guide alongside `video-library.md`, `audio-music-sfx-and-voice.md`, and `shot-director` whenever recreating talking-head reels, hybrid motion explainers, or pure motion-graphics spots with `/reanimate` or building from scratch.

---

## 1. Frame Rates & Audio Mastering Targets (Measured Across Reference Corpus)

| Video Type | Target FPS | Mean Loudness | Peak Ceiling | Pacing Cadence |
| :--- | :--- | :--- | :--- | :--- |
| **Talking-Head + Cutaway Hybrid** | `25 fps` or `30 fps` | `-11` to `-14 LUFS` | `0.0 dB` (limiter) | Cut or graphic beat every `1.0–2.2 s`; subtle jump-cut punches (`1.0x ↔ 1.08x`) |
| **High-Velocity SaaS / Motion Graphics** | `30 fps` | `-15` to `-18 LUFS` | `-1.0 dB` | Beat change every `0.8–2.0 s`; zero dead frames (perpetual micro-drift) |
| **3D Cinematic Device / Product Flythrough** | `24 fps` | `-18` to `-24 LUFS` | `-2.0 dB` | Smooth camera continuity (`ease: power2.inOut`) over `1.5–3.0 s` arcs |

---

## 2. Talking-Head Cinematography, Lighting & Performance

### Camera, Lens & Framing
- **Full-Bleed Portrait (`9:16`):** Medium close-up (chest-up), eye-line anchored cleanly at `33–38%` from top edge, headroom `8–12%`, background softly defocused (`f/1.8–f/2.8` equivalent shallow DoF).
- **Split 50/50 / PiP Layout:** Subject occupies lower `48–52%` of frame; upper `48–52%` becomes a dedicated stage for motion cutaways, browsers, or kinetic diagrams—eliminating visual collision between hands and graphics.
- **Locked Before/After Split (`32% / 64%`):** Same camera angle/take placed side-by-side (`Before` smaller left card vs `After` larger right card) so rotoscoped depth text and VFX enhancements prove transformation instantly.

### 3-Point + Practical Lighting Recipe
1. **Key Light:** Soft diffused key at `40–45°` camera-left or right (`5000–5600K` neutral daylight), wrapping softly across cheek and brow without harsh nose shadows.
2. **Warm Practical Accent:** Small desk lamp (`2700–3200K`) or monitor glow in the background midground to separate warm skin tones from cool walls.
3. **Neon / LED Tube Rim:** Vertical LED tube or RGB accent strip (`cyan`, `violet`, or `magenta`) positioned behind one shoulder for crisp hair/shoulder separation and modern creator studio depth.

### Subject Actions, Micro-Expressions & Mic Discipline
- **Hook Posture (`0.0s–1.5s`):** Lean slightly toward the lens (`5–10%` closer), brows lifted, direct eye contact, open-palm or clasped-hand posture to signal urgency.
- **Wireless Mini-Mic:** Hold or clip small wireless mic `5–10 cm` below the chin—never covering the mouth so lip-sync and bottom/center captions remain unobstructed.
- **Rotoscoped Depth Layering:** When placing oversized typography behind a speaker, layer cleanly: `Background (z:0) → Oversized Echo Word (z:1) → Rotoscoped Speaker Silhouette (z:2) → Foreground Highlight Text / Icons (z:3)`.

---

## 3. Typography, Caption & Safe-Zone Positioning

| Layer | Placement (`9:16`) | Visual Treatment |
| :--- | :--- | :--- |
| **Top Progress / Step Breadcrumb** | `3–8%` Y | Segmented thin bars, pill badge (`01 OPEN \| 02 INSTALL`), or creator handle pill (`left/right`). |
| **Primary Headline / Callout** | `10–22%` Y | Slightly bold (`600–700`) tight-tracking grotesque (`-0.025em`) mixed with selective *italic* editorial serif (`1.2–1.5x` accent); intentional single-accent keyword highlights via **acid-lime/pastel pill wipes** (`scaleX: 0 → 1`) or **focal blur-in** (`blur(6px) → 0`). |
| **Center Hero Stage** | `24–72%` Y | 3D tilted UI cards (`rotateY ±14°`), circular/eclipse morphs, Bento grids, odometers, or vector metaphors. |
| **Word-Synced Captions** | `48–52%` Y (split seam) or `76–82%` Y (dark pill) | Cinematic entrance & exit animations (spring/cubic scale + slide/fade, never abrupt snaps). Single active spoken word highlighted via intentional accent color (`crimson`, `lime`, `coral`), solid pill background, or **design-tool blue selection frame with corner handles**; minimum `>= 28px` at `1080p` (`360px` legible). |
| **Bottom Persistent Anchor** | `82–92%` Y | Reactive cartoon avatar (swapping facial expressions + popping micro-emojis per beat) OR 3D-tilted live multi-track DAW timeline scrubber synced to playhead. |

---

## 4. High-Craft Transition & Micro-Motion Toolkit

- **Color Polarity Wipes:** Hard vertical/horizontal sweeps (`0.22–0.28s`, `power3.inOut`) or curved horizon arcs snapping between stark light (`#ECECEE`) and deep charcoal (`#060709`).
- **Inversion Flash (`0.4s`):** Brief pure `#FFFFFF` flash frame centered around a scaling emblem before dropping into dark mode.
- **Film-Burn / Light-Leak Whip (`0.15–0.25s`):** Bright amber-orange vertical light-streak blur bridging live-action talking head into crisp vector or UI cutaways.
- **Torn-Paper Mask:** Jagged white-edged paper rip revealing a contrasted sky/cutout layer underneath.
- **Screen-Portal Continuity:** Push camera straight through a device screen (`scale 1.0 → 3.5`) into full-bleed footage, avoiding a hard jump cut.
- **Perpetual Micro-Life:** Keep subtle background drift (`±2%` gradient/mesh orbit), `6–8 fps` stepped cutout wiggle (`±1.5°`), or subtle card Z-hover so **zero frames are ever dead static**.
