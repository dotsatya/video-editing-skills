# Motion & Design Pattern 01: Fluted Sage Glass · Modular UI Cards · Pan/Zoom & Kinetic Morphs

Pure visual design, UI layout, transition, 3D/depth, and time-space choreography reference.

---

## 1. Visual & Surface System

### Fluted Glass Gradient Backdrop
- **Base gradient:** Diagonal soft radial/linear blend from muted sage-emerald (`#4C8B72` / `#5DA184`) in opposing corners to warm off-white/mint (`#EEF5F1` / `#F7FAF8`) across the focal light zone.
- **Vertical fluted glass ribs:** ~30–36 repeating vertical translucent columns across the frame with soft left-to-right specular falloff (`linear-gradient(90deg, rgba(255,255,255,0.22) 0%, rgba(255,255,255,0) 85%)`), adding subtle optical depth without competing with foreground UI.

### Surface & Contrast Tokens
- **Light UI cards:** `#FFFFFF` / `#F8FAF9`, generous corner radius (`16px–24px`), soft ambient elevation shadow (`0 20px 50px rgba(15, 45, 32, 0.10)`).
- **Dark contrast / workspace frames:** Deep charcoal-emerald (`#141A17` / `#181E1B`) with `1px` subtle `#26332D` borders.
- **Primary accent:** Forest/emerald green (`#1E6F4E` / `#227A56`) for active highlights, selected pills, CTAs, and primary display headlines.
- **Alert / negative accent:** Soft coral/rose (`#E05260` / `#FDE8EA`) for warning pills, draining bars, tilted cost stamps, and rejection marks.
- **Frosted / orbiting pills:** Translucent tinted pills (`rgba(155, 200, 178, 0.38)` with `1px solid rgba(30, 111, 78, 0.35)` and soft backdrop blur).

---

## 2. Time-Space & Beat Choreography

### Beat 1: Kinetic Headline Morph (`0.0s–2.0s`)
- **Layout:** Centered bold display typography over open fluted backdrop (`50%+` negative space).
- **Motion:** Words/characters enter with staggered scale (`0.72 → 1.0`), slight Z-rotation (`-6° → 0°`), and soft motion blur clearing (`blur(6px) → blur(0)`).

### Beat 2: Modular Card Fan-Out (`2.0s–6.0s`)
- **Layout:** 1 card → 2 cards → 3-column horizontal card grid (`16px–24px` gaps).
- **Motion & Time-Space:**
  1. First card pops in centered.
  2. First card slides left to make room as the second card rises from below-right.
  3. Third card inserts between them, smoothly reflowing the outer two cards into a balanced 3-card row.
- **Micro-UI motion:** Active calendar date pill pulses/highlights; selected time chip & header counter badge update inside the static card shell.

### Beat 3: 3-Device Scale Depth Fan + Overlapping Store Pills (`6.0s–8.5s`)
- **Layout:** Three vertical mobile device frames arranged horizontally; center phone sits at full foreground scale (`1.0`) while flanking phones sit slightly recessed (`~0.88` scale) and vertically staggered.
- **3D & Layering:** Elevated dark pill badges pop in overlapping the outer edges of the left/right phones at a higher `z-index` with tighter drop shadows.

### Beat 4: Frosted Reveal + Staggered Timeline Chips + Tilted Stamp Slam (`8.5s–12.0s`)
- **Layout:** Floating avatar badge centered above a wide frosted glass container.
- **Motion:** Container expands into a clean white card; step pills (`Step 1` → `Step 6`) cascade left-to-right in a diagonal/stepped stagger (`~0.1s` apart), capped by a tilted (`-6°`) bordered highlight badge slamming in with spring overshoot (`scale 1.35 → 1.0`).

### Beat 5: Orbiting Peripheral Chips + Dual Contrast Cards (`12.0s–15.0s`, `26.0s–28.5s`)
- **Layout:** Centered headline or side-by-side comparison cards (dark charcoal card on left, crisp white card on right).
- **3D & Space:** 6 tilted icon chips (`±10° to ±18°` rotation, muted contrast) float slowly in the outer corners/margins, framing the center without colliding with card edges.
- **Micro-UI motion:** Inside cards: prompt pill reveal, status text swap, and animated draining progress bar.

### Beat 6: Stacked Row Pills + Summary Warning Snap (`15.0s–18.0s`)
- **Layout:** Three wide horizontal white pill rows stacked vertically (`gap: 12px`), each holding a left label/icon and a right status pill, plus one contrasting bottom badge.
- **Motion:** Rows stagger upward (`0.12s` offset), followed by the bottom summary badge snapping in below.

### Beat 7: Icon-to-Wordmark Horizontal Expand (`18.0s–20.0s`)
- **Layout:** Single rounded-square icon centered on open fluted backdrop.
- **Motion:** Holds center briefly (`0.4s`), then translates left while the wordmark unmasks/slides smoothly out to the right.

### Beat 8: Full UI Frame + Animated Cursor + Modal Depth Scrim (`20.0s–26.0s`)
- **Layout:** Centered rounded application window (`~85%` viewport width) with generous backdrop margin.
- **Motion:**
  1. Smooth cross-cut between workspace frame and live output preview frame.
  2. Animated cursor glides smoothly along a curved path, clicks a selector pill (hover/active fill state), then clicks primary CTA.
  3. Full window dims behind a dark backdrop scrim while an elevated white checklist modal scales in (`0.94 → 1.0`) with a live filling progress bar.

### Beat 9: Deep Camera Pan & Zoom into Split UI (`29.0s–35.0s`)
- **Layout:** Full-frame dark workspace transitions into a split prompt/preview layout.
- **Camera Time-Space:** Instead of a hard cut, the virtual camera smoothly zooms (`scale: 1.0 → 1.55`) and pans toward the active chat + live preview region (`ease: power2.inOut`), then pulls back / cross-transitions to a contrasting light-theme preview.

### Beat 10: Split Workspace + Live State Swaps Inside Locked Device (`35.0s–47.5s`)
- **Layout:** Left column holds headline + prompt input; right column holds a live mobile device frame (`1/3` width). Transitions via zoom into a full split code/activity log (left) + live emulator (right).
- **Motion:** Keep the outer IDE and device bezel locked in place while only the inner device screen cross-fades between color themes and numeric states in response to prompt changes—proving real-time interactivity with zero disorienting camera jumps.

### Beat 11: Edge-Docked Feature Pills (`48.0s–57.5s`)
- **Layout:** Wide rounded light UI frame centered with clean side margins.
- **Motion:** Dark-accent rectangular pills with crisp icons slide horizontally from outside the left and right viewport boundaries to overlap the outer border of the UI frame (`z-index` above card).

### Beat 12: Staggered Profile Nodes + SVG Bezier Flow + Rejection Exit (`58.0s–61.5s`)
- **Layout:** Centered hook headline → 3 horizontally staggered floating profile cards (center card elevated higher) above a single bottom summary pill.
- **Motion:**
  1. Curved SVG Bezier connector lines draw downward (`stroke-dashoffset → 0`) from the bottom edge of each card, converging toward the bottom pill.
  2. **Rejection Exit:** Faint coral `✕` marks fade over each card as the cards sink downward (`+28px`) and fade out (`opacity → 0`).

### Beat 13: Camera Pan/Zoom Branding Swap + Elevated 3-Tier Cards + Slide-Over Drawer (`62.0s–76.5s`)
- **Camera Pan/Zoom:** Smooth zoom into settings controls + live preview header as logo, palette, and text swap dynamically in place.
- **Z-Elevation Pricing Grid:** 3 side-by-side rounded cards where the middle card uses a dark surface, taller height, and deeper shadow to sit forward in Z-space ahead of the two light flanking cards.
- **Split Drift:** Slow continuous horizontal camera pan across a high-contrast dark-left / light-right split screen.
- **Slide-Over Drawer:** Full-width data table dims under a dark scrim as a right-hand drawer slides in cleanly from the right edge.

### Beat 14: Frosted Background UI + Kinetic Headline + Orbiting Pill Swap (`77.0s–83.0s`)
- **Layout:** Crisp UI frame sits centered, then softens/frosts (`opacity ~0.35–0.45`, low contrast) to become a textural mid-ground layer.
- **Motion:**
  1. Foreground kinetic display headline morphs character-by-character over the frosted UI.
  2. **7 translucent mint pills** float in an irregular perimeter ring around the center (`Logins`, `Payments`, `Live Today`, etc.).
  3. Headline morphs to its second phrase while the **perimeter pills swap/morph** smoothly to a second set of 6 pills.
  4. **Outro:** All cards and pills clear cleanly to reveal centered minimal typography over the calm fluted backdrop.

---

## 3. Reusable Implementation Recipes (GSAP / HyperFrames & Framer Motion)

### Fluted Glass Backdrop (Pure CSS)
```css
.fluted-bg {
  background:
    repeating-linear-gradient(
      90deg,
      rgba(255, 255, 255, 0.18) 0px,
      rgba(255, 255, 255, 0.02) 44px,
      rgba(255, 255, 255, 0.0) 48px
    ),
    radial-gradient(circle at 22% 72%, rgba(255, 255, 255, 0.92) 0%, transparent 55%),
    linear-gradient(135deg, #5da184 0%, #dbece3 48%, #5da184 100%);
}
```

### Kinetic Per-Character Morph (GSAP / HyperFrames)
```js
tl.from(".kinetic-title .char", {
  opacity: 0,
  scale: 0.72,
  y: 10,
  rotateZ: -6,
  filter: "blur(6px)",
  duration: 0.45,
  stagger: 0.025,
  ease: "back.out(1.4)"
});
```

### Camera Pan & Zoom Without Hard Cuts (GSAP / HyperFrames)
```js
tl.to(".camera-stage", {
  scale: 1.55,
  xPercent: -16,
  yPercent: 8,
  duration: 0.9,
  ease: "power2.inOut"
});
```

### Animated SVG Bezier Connector Draw (GSAP / HyperFrames)
```js
// Initialize strokeDasharray and strokeDashoffset = path.getTotalLength()
tl.to(".connector-path", {
  strokeDashoffset: 0,
  duration: 0.8,
  stagger: 0.12,
  ease: "power2.inOut"
});
```
