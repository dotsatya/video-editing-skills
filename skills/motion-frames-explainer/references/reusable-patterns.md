# Reusable Motion & HyperFrames Patterns

For full analyzed demo breakdowns and recipes, also check the [Reference Video Library](video-library.md).

## Frame Archetypes
- **Hook Frame**: Bold display statement over a soft vertical-stripe (fluted glass) or clean brand gradient with kinetic per-character scale/blur/fade entrance.
- **Modular Card Fan-Out Frame**: Cards enter sequentially—first centered, then sliding outward as sibling cards rise or insert to form a balanced 2- or 3-column grid.
- **UI Focus / Camera Pan & Zoom Frame**: Clean product screenshot or screen clip inside a rounded card with smooth camera scale zoom (`1.4x–1.8x`) and pan onto the active UI control, chat prompt, or live preview panel.
- **Split IDE + Live Emulator Frame**: Code/prompt stream on one side with a locked device mockup on the other where only the inner app state/theme swaps dynamically.
- **Split or Multi-Card Frame**: High-contrast dark vs. light comparison cards, staggered step/week pills (`Week 1` → `Week 6`) capped by a tilted stamp slam, or multi-device previews (3-phone scale hierarchy with foreground hero + overlapping store badges).
- **Badge / Orbiting Callout Frame**: Central UI preview (optionally frosted/dimmed under a kinetic headline) surrounded by orbiting feature pills, tilted margin chips, or edge-docked icon pills sliding in from viewport borders.
- **Flow Connector / Agency Diagram Frame**: Staggered entity/profile cards linked by animated SVG Bezier paths (`stroke-dashoffset`) converging into a summary pill; can exit with rejection `✕` stamps + downward fade.
- **Modal / Slide-Over Drawer Frame**: Dimmed full-screen UI scrim behind an elevated checklist modal or right-edge configuration drawer.
- **Outro Frame**: Icon-to-wordmark reveal or clean centered brand domain on a calm, high-contrast fluted/gradient finish.

## Transition & Motion Rules
- Drive animation states from explicit frame numbers or audio timestamps rather than arbitrary CSS delays.
- Use snappy spring curves (`back.out` / Framer springs) for UI cards, pills, badges, and stamp slams; use smooth cubic/sine eases for camera pans, zooms, SVG path draws, and scene transitions.
- Keep each beat focused on one primary visual action so text and UI controls remain easy to read.
- Reuse outer frames across live state changes (e.g., prompt-to-theme swaps or brand-logo swaps) instead of hard cutting the entire viewport.

## Depth & 3D Accents
- Create depth primarily through layered surfaces, fluted glass vertical ribs, drop shadows, subtle perspective tilts, and foreground/background scale separation.
- Use elevated dark cards (e.g., middle pricing tier) or dimmed modal/drawer scrims to separate Z-layers cleanly.
- Keep 3D tilt angles subtle (`±4° to ±15°` on decorative chips/stamps, near-flat on core UI) so UI labels and typography never distort or clip.

## Starter Prompt Template
Use my motion-frames-explainer skill and references/reusable-patterns.md to create a scene-by-scene plan and motion/HyperFrames implementation for [PROJECT_OR_PRODUCT_NAME].

- Voiceover / Script: [PASTE SCRIPT OR AUDIO FILE]
- Target Duration & Aspect Ratio: [e.g., 45s or 60s, 16:9 or 9:16]
- Visual Style & Palette: [e.g., soft vertical-stripe sage/mint with light/dark rounded cards, OR custom brand colors]
- Reference Inspiration: [e.g., match the zoom, card, and badge pacing from the demo video, adapted to this product]
- Available Assets: [LIST SCREENSHOTS, CLIPS, OR COMPONENTS]

Deliver:
1. Timestamped or frame-indexed scene breakdown synced to the voiceover
2. HyperFrame layout, transition, and depth/3D cues per scene
3. Component/motion structure and exact media assets needed next
