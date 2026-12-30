# Motion Frames Reference Design Library

A growing catalog of pure visual design, motion choreography, transition, UI-frame, 3D/depth, and time-space references extracted from analyzed videos.

> **Privacy & Longevity Rule:** Never record company names, product names, business/story context, video dimensions/aspect ratios, or source filenames/paths. Store only reusable visual, motion, UI, 3D, and time-space design patterns.

## Index of Saved Motion References

| ID | Design Style Title | Visual Surface & Palette | Key Motion, Transition, 3D & Time-Space Patterns |
| :--- | :--- | :--- | :--- |
| **01** | [Fluted Sage Glass · Modular UI Cards · Pan/Zoom & Kinetic Morphs](videos/01-fluted-sage-saas-motion.md) | Fluted vertical-rib glass gradient (sage-emerald & warm mint), crisp white & dark charcoal rounded cards, forest-green & coral accents | Kinetic per-char scale/blur morphs, 3-card slide-push fan-out, 3-phone Z-scale hierarchy + overlapping badges, staggered step pills + tilted stamp slam, orbiting tilted margin chips, icon-to-wordmark expand, cursor path click + modal scrim, smooth camera pan/zoom into split workspace, locked-bezel live theme swaps, edge-docked icon pills, SVG Bezier connector draw + `✕` sink-fade exit, elevated middle tier card, slide-over drawer dim, frosted mid-ground UI + orbiting perimeter pill swap |
| **02** | [Halftone Newspaper Collage · Split-Word Z-Depth · Dual-Tone Editorial](videos/02-halftone-newspaper-collage.md) | Off-white halftone newsprint (`#F2EFE9`) & crimson brick climax (`#B71C1C`), Ink Black (`#111113`), Editorial Crimson (`#E11D2E`), Sticker White (`#FFFFFF`) | Split-word Z-depth prop sandwich, coarse Ben-Day halftone bust cutouts with thick white die-cut sticker outlines, 3-tier heavy-sans + oversized red italic serif contrast lockups, overlapping bust-over-type layering, bottom-center dark karaoke subtitle pill with red active word, stop-motion poster wiggle + drifting paper flecks |

---

## How to Use This Library When Building a New Video

1. Select one or more entries from the index based on the desired **Visual Surface & Palette** and **Motion / Transition / 3D Patterns**.
2. Read the corresponding `references/videos/NN-<slug>.md` file for exact time-space choreography, layering rules, and CSS/GSAP/Framer Motion recipes.
3. Mix and match patterns across entries (for instance, pairing one reference's backdrop & camera pan/zoom with another's card transitions or 3D tilts).

## How to Add a Future Reference Video

Whenever the user shares a new video for inspiration:
1. Inspect the video temporarily (extract per-second contact sheets and key transition frames into a scratch folder).
2. Extract **only** visual design, UI layouts, color/surface/lighting tokens, motion curves, transitions, camera pan/zooms, 3D/depth layering, and time-space pacing.
3. **Omit** all source filenames/paths, company/brand names, product domain context, and video resolution/aspect-ratio specs.
4. Save as `references/videos/NN-<design-slug>.md` (incrementing `NN`: `02`, `03`, ...), add a row to the index above, and promote any general archetypes to [reusable-patterns.md](reusable-patterns.md).
