# Reusable Motion & HyperFrames Patterns

For full analyzed demo breakdowns and recipes, also check the [Reference Video Library](video-library.md).

## Two caption treatments

For motion graphics use [15 · Ember iris](videos/15-ember-iris.md) first. Carry one focus point through the transition. Parent the black disc, rim and falloff to that point. Keep the text and pointer separate. Match a closing period or letter counter to the next opening. A first pass contracts from about 82% to 48%, 30% and 24% of picture width over 0, 67, 167 and 267 ms from the first sampled 82% state. Refit the curve for the new focal distance.

Clip a warm vertical metallic ramp to the headline. Place the narrow dark band just below its middle. Reserve the bright glint for one stress. Pair it with fine italic connective words and small tracked mono controls. For a press, anchor the pointer by the tip, attach the ripple to the same local point and place the tick on feedback. Allow the group to return to a readable hold.

Read [14 · Ink and ivory](videos/14-ink-and-ivory.md) and [10 · Obsidian grid](videos/10-obsidian-blueprint-code-reel.md). For primary 14, shape both lines once. Reveal a word through a baseline mask. For a bright fill on dark, clip an ink copy to the growing rectangle and clip the white copy to its complement. Sample the sweep at equal intervals over 267 ms using approximate widths of 1%, 4%, 14%, 34%, 66%, 86%, 96%, 99%, 100%. Reserve a readable hold.

For companion 10 keep one box per word in a completed line. Try an opacity rise with a 96% → 107% → 100% scale over 230 ms. Brighten with the voice and reduce the previous word to legible gray. Keep a steady grid while state changes inside it. In either treatment use one primary motion per idea and retime to the new spoken onsets.

## Frame Archetypes
- **Hook Frame**: Bold display statement over a soft vertical-stripe (fluted glass) or clean brand gradient with kinetic per-character scale/blur/fade entrance.
- **Modular Card Fan-Out Frame**: Cards enter sequentially—first centered, then sliding outward as sibling cards rise or insert to form a balanced 2- or 3-column grid.
- **UI Focus / Camera Pan & Zoom Frame**: Clean product screenshot or screen clip inside a rounded card with smooth camera scale zoom (`1.4x–1.8x`) and pan onto the active UI control, chat prompt, or live preview panel.
- **Split IDE + Live Emulator Frame**: Code/prompt stream on one side with a locked device mockup on the other where only the inner app state/theme swaps dynamically.
- **Split or Multi-Card Frame**: High-contrast dark vs. light comparison cards, staggered step/week pills (`Week 1` → `Week 6`) capped by a tilted stamp slam, or multi-device previews (3-phone scale hierarchy with foreground hero + overlapping store badges).
- **Badge / Orbiting Callout Frame**: Central UI preview (optionally frosted/dimmed under a kinetic headline) surrounded by orbiting feature pills, tilted margin chips, or edge-docked icon pills sliding in from viewport borders.
- **Flow Connector / Agency Diagram Frame**: Staggered entity/profile cards linked by animated SVG Bezier paths (`stroke-dashoffset`) converging into a summary pill; can exit with rejection `✕` stamps + downward fade.
- **Modal / Slide-Over Drawer Frame**: Dimmed full-screen UI scrim behind an elevated checklist modal or right-edge configuration drawer.
- **Eclipse Morph / Iris Reveal Frame**: Glowing horizon dome flattening into a floating search bar whose submit action irises directly into full-bleed media output (`03`).
- **Locked DAW Timeline Split Frame**: Top rounded viewport playing motion demo in exact sync with a 3D-tilted multi-track timeline + moving playhead below (`04`, `13`).
- **Rotoscoped Dual-Depth Talking-Head Frame**: Layered `Background → Oversized Echo Display Word → Rotoscoped Speaker Silhouette → Foreground Kinetic Accent + Icons`, or `50/50` split PiP with speaker below and motion cutaways above (`07`, `13`).
- **Dual-Polarity Wipe & Reactive Avatar Frame**: Stark light ↔ dark wipe sweeps anchored by a top segmented bar and a bottom cartoon avatar swapping facial expressions per beat (`11`).
- **Split-Portrait Triangulation & Searchlight Frame**: Vertical-splitting portrait sandwiching a 3D centerpiece with geometric hairline tethers, followed by a dark overhead 360° volumetric spotlight sweep (`08`).
- **Live Motion-Parameter Gauge Quartet**: Side-by-side glass cards showing real-time `cuts/sec` bars, `Aa` blur-in spec, SVG Bezier easing graph, and live waveform mood (`12`).
- **Outro Frame**: Icon-to-wordmark reveal, 3D phone pull-back, or clean centered brand domain on a calm, high-contrast fluted/gradient finish.

## Transition & Motion Rules
- Drive animation states from explicit frame numbers or audio timestamps rather than arbitrary CSS delays.
- Use snappy spring curves (`back.out` / Framer springs) for UI cards, pills, badges, and stamp slams; use smooth cubic/sine eases for camera pans, zooms, SVG path draws, and scene transitions.
- Keep each beat focused on one primary visual action so text and UI controls remain easy to read.
- Reuse outer frames across live state changes (e.g., prompt-to-theme swaps or brand-logo swaps) instead of hard cutting the entire viewport.
- Bridge live-action talking heads to crisp vector/UI cutaways with **orange-amber film-burn whip flashes** (`0.15–0.25s`), **torn-paper reveals**, **brief white inversion flashes (`0.4s`)**, or **screen-portal camera push-ins**.
- Target empirical mastering specs: `24–30 fps` (`24 fps` cinematic flythroughs, `25/30 fps` talking-head & UI), mean loudness `-11 to -18 LUFS` (punchy talking-head `-11 to -14 LUFS`), zero dead static frames.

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
