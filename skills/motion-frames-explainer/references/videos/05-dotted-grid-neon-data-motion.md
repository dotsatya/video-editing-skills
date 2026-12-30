# Motion & Design Pattern 05: Dotted Matrix · Glowing Bezier Growth Curve

Pure visual design, UI layout, transition, 3D/depth, and time-space choreography reference for dark fintech/analytics growth charts.

---

## 1. Visual Surfaces & Color Tokens

| Token | Hex / Value | Usage |
| :--- | :--- | :--- |
| **Deep Violet Void** | `#080612` | Primary dark canvas. |
| **Micro-Dot Matrix** | `radial-gradient(rgba(168, 85, 247, 0.22) 1px, transparent 1px)` (`12px × 12px` grid) | Subtle dark purple dot-matrix texture covering the entire canvas. |
| **Plasma Violet Orb** | `#A855F7` → `#E879F9` with outer bloom (`0 0 24px #A855F7`) | Leading glowing head drawing the growth curve path. |
| **Curve Trace Stroke** | `#E5E7EB` → `#A855F7` (`2.5px` stroke) | Smooth exponential Bezier trajectory left behind the moving plasma orb. |
| **Glass Milestone Pill** | `rgba(24, 20, 38, 0.85)` with `1px solid rgba(168, 85, 247, 0.35)` | Compact horizontal pill badges with mini icons anchored along the curve. |

---

## 2. Layout, Framing & Motion Choreography

1. **Orb Lead-In (`0.0s–2.8s`):** Plasma violet orb enters from lower-left (`stroke-dashoffset` exponential Bezier path), drawing a thin crisp glowing line upward while camera tracks slightly behind/ahead of the orb tip.
2. **Staggered Milestone Pills (`2.8s–4.8s`):** Three glass milestone pills (`pill 1`, `pill 2`, `pill 3`) pop cleanly (`scale: 0.7 → 1.0`, `opacity: 0 → 1`) directly beside glowing anchor nodes on the curve (`0.35s` apart).
3. **Top-Right Headline Drift (`3.0s–5.0s`):** Clean two-line light sans-serif headline descends gently from top-right (`y: -18px → 0px`, `opacity: 0 → 1`).
4. **Full Window Pull-Back (`5.0s–6.5s`):** Camera zooms smoothly out (`scale: 1.45 → 1.0`) to reveal a rounded dark window frame with macOS traffic-light dots (`#FF5F56`, `#FFBD2E`, `#27C93F`), Y-axis scale ticks (`5B`, `50B`, `1T`), X-axis span (`2025`–`2030`), and a large subtle translucent purple metric callout (`10x`) centered beneath the curve peak.
