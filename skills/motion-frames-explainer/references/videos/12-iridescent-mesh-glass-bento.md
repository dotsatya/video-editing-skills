# Motion & Design Pattern 12: Iridescent Pastel Mesh · Glass Bento · Live Parameter Gauges

Pure visual design, UI layout, transition, 3D/depth, and time-space choreography reference for luminous glassmorphism UI explainers with live audio/motion meter visuals.

---

## 1. Visual Surfaces & Color Tokens

| Token | Hex / Value | Usage |
| :--- | :--- | :--- |
| **Iridescent Mesh Blur** | Soft blurred orbs of lavender (`#C4B5FD`), rose (`#F9A8D4`), sky (`#93C5FD`), and peach (`#FDBA74`) over `#F3F0FF` | Dreamy organic pastel background that drifts gently (`2–4%` slow position drift). |
| **Midnight Violet Contrast** | `#0D0A1A` | Dark problem/pain contrast sections broken cleanly by a glowing red switch (`28.5s`) or stacked negative pills (`5.0s–10.0s`). |
| **Frosted Glass Cards** | `rgba(255, 255, 255, 0.58)` with `backdrop-filter: blur(20px)` + `1px solid rgba(255, 255, 255, 0.75)` | All Bento grids, parameter widgets, drop zones, and toast notifications. |
| **Gradient Display Accent** | `linear-gradient(90deg, #6366F1 0%, #EC4899 55%, #F97316 100%)` | Applied cleanly to emphasized headline keywords (`style`, `references`, `better`). |

---

## 2. Signature Motion & Data Modules

1. **Dark Stacked Pill Cascade (`5.0s–10.0s`):** On midnight violet canvas, short multi-colored rounded pills stack vertically one-by-one (`→`, `×`, `↓`, orange alert pill, purple prompt pill) while a pulsing red `?` hovers bottom-right.
2. **Orbiting Brain Parameter Ring (`11.0s–13.5s`):** 3D brain rests inside a glowing pink-white glass circle surrounded by 5 rotating mini glass tiles (`typography`, `pen`, `music`, `palette`, `film`), transitioning smoothly into a multi-tile Bento selector grid with animated green checkmarks and an ascending `%` understanding bar (`0% → 29% → 30%`).
3. **Drag-and-Drop Reference Fan (`18.0s–21.5s`):** Fanned mobile reel deck compresses into a single bright card dragged by an animated cursor into a dashed `+ Drop reference here` zone, immediately sprouting 4 live extraction pills (`Cuts`, `Text`, `Motion`, `Music`) + green verified footer pill.
4. **Live Motion-Analysis Card Quartet (`22.0s–28.0s`):** Four consecutive glass cards visualize each extracted parameter dynamically:
   - **Cut Pace Card:** Stepped vertical color blocks lighting up beside a live tabular rate (`0.0 → 2.3 → 2.4 cuts/sec`) + moving playhead bar.
   - **Kinetic Type Card:** Oversized `Aa` paired with `Kinetic` (`blur-in · mask · stagger` micro-caption).
   - **Easing Curve Card:** Animated SVG cubic-bezier path drawing smoothly with moving hollow node (`spring · ease-out`).
   - **Audio Mood Card:** Live multi-bar pastel-to-crimson waveform dancing beneath `⚡ Mood: Energetic` badge.
5. **Dual-Screen Radial Style Gauge + Comparison Columns (`36.5s–52.0s`):** Circular SVG stroke ring fills smoothly (`0% → 81% → 98%`) beside `Style match`; closes with dual tall vertical rounded glass containers filling proportionally (`purple = orange`) across an `=` sign to visualize parity.
