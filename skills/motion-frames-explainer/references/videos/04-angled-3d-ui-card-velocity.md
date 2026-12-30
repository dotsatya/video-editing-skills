# Motion & Design Pattern 04: Tilted 3D UI Cards · Flash Inversion · Locked Timeline Sync

Pure visual design, UI layout, transition, 3D/depth, and time-space choreography reference for high-velocity UI demos and timeline-synced showcases.

---

## 1. Visual Surfaces & Color Tokens

| Token | Hex / Value | Usage |
| :--- | :--- | :--- |
| **Pitch Stage** | `#050505` / `#080B09` | Deep dark studio stage with subtle corner emerald radial tint (`rgba(29, 185, 84, 0.14)`). |
| **Pure Inversion Flash** | `#FFFFFF` | Single-beat (`0.4–0.6s`) stark white contrast flash that resets visual tension around an expanding center emblem. |
| **Search / Card Dark** | `#181A1F` | Dark pill search bar and player controls with subtle top-edge specular border. |
| **Vibrant Card Accents** | `#0D1B3E` (Navy) · `#A16207` (Amber) · `#0B4F23` (Emerald) | Full-bleed category cards tilting into view during horizontal browsing beats. |
| **Ambient Blurred Backdrop** | Blurred scaled copy of hero palette (`blur(40px)`) | Used in split-viewport layouts behind a centered rounded playback window and a lower 3D timeline rig. |

---

## 2. Core Layout & Camera Geometry

### A. Single-Frame 3D Perspective UI Flow
- **Tilted Search Bar (`rotateX(12deg) rotateZ(-8deg)`):** Search capsule enters angled in 3D space, flattens as camera zooms into the right-hand magnifying glass, types placeholder prompt (`What do you want to play?`), and receives a crisp pointer click.
- **Skewed Card Carousel & Album Thumbnails:** Category cards swing in on Y/Z perspective (`perspective(1000px) rotateY(-14deg)`), featuring crisp rounded typography top-left and an **angled floating square artwork tile** sliding up from the bottom-right corner (`rotateZ(-10deg) scale(0.85 → 1.0)`).
- **Flush Player Zoom:** Camera pushes directly into the active card until it becomes a full-bleed dark mobile player interface (cover art, track title, verified green dot, time scrubber `0:00 — 5:35`, centered circular white `Pause` button + skip/shuffle icons), then collapses inward to a centered circular icon + unmasking wordmark.

### B. Locked Mini-DAW Timeline Split View
- **Top `46%`:** Centered `16:9` rounded viewport (`border-radius: 14px`, soft ambient shadow) playing the UI demo, topped by a small floating creator subscribe badge that clicks from dark pill → white/red subscribe state (`0.5s–2.0s`).
- **Bottom `54%`:** **3D-tilted video editor multi-track timeline (`rotateX(26deg) perspective(900px)`)** featuring color-coded clip bars (`teal`, `coral`, `lavender`, `yellow`), audio waveform layer, and a crisp vertical white playhead sweeping left-to-right **in frame-exact lockstep** with every cut, zoom, and UI click occurring in the top viewport.

---

## 3. Motion & Pacing Rules

- **Inversion Flash Beat:** Hold stark white inversion frame for `0.4–0.5s` right as the circular emblem shrinks/expands, then snap cleanly to dark mode.
- **Camera Velocity:** Pair fast `power3.inOut` camera zooms (`0.35s`) between angled cards with tiny residual Z-drift (`±1.5°`) while held so UI frames feel suspended in physical space.
