---
name: motion-frames-explainer
description: "Create SaaS motion explainer videos, animated UI frames, transitions, 3D or depth effects, and motion choreography using Framer Motion, HyperMotion, or frame-driven animation patterns. Use when building promotional or product videos, UI motion sequences, animated graphics, editing plans, or hyperframe layouts from a reference style or voiceover script."
---

# Motion Frames Explainer

## Summary

Turn product scripts, UI captures, and reference motion styles into structured animated frames, transitions, depth/3D cues, and frame-timed choreography. Use it whenever producing promotional videos, animated UI showcases, or reusable motion frame patterns.

## When to Use

- Creating promotional or product explainer videos from a script or voiceover
- Designing UI card transitions, zooms, pans, floating badges, SVG flow connectors, or callouts
- Planning hyperframe compositions, multi-panel layouts, or depth/3D visual accents
- Generating reusable animation specs or motion code for web or video tools
- Analyzing and archiving new reference/demo videos into the skill's reference library

## Steps

1. **Consult Saved References & Deconstruct Script**: Read [references/video-library.md](references/video-library.md), [references/reusable-patterns.md](references/reusable-patterns.md), [references/cinematography-and-microdetails.md](references/cinematography-and-microdetails.md), and [references/audio-music-sfx-and-voice.md](references/audio-music-sfx-and-voice.md) to select matching visual systems, typography/safe-zone placements, camera/lighting/expression rules, transitions, and human-like voice/music/SFX mixing. Break the voiceover script into timed beats or scenes (hook, problem/pain, feature demos, comparison/proof, and closing brand frame).
2. **Define the Visual System and Hyperframes**: Set a consistent, professional, luxurious, neat backdrop (such as a fluted vertical-stripe sage/mint gradient), surface contrast (light and dark rounded cards), clean 3-tier typography hierarchy (**slightly bold `600–700` weight with selective *italic* emphasis** + **intentional single-accent keyword highlighting**), verified web fonts, and reusable frame templates (modular card fan-out, full-bleed UI pan/zoom, split IDE + emulator, multi-device hierarchy, or frosted UI with orbiting feature pills). Measure exact `(x, y, w, h)` box bounds and enforce mobile readability (`>= 2.6%` of short side / `360px` legible) + platform safe zones.
3. **Specify Motion, Captions, Transitions, and Depth**: Map every element to explicit timing or frame ranges rather than random delays. Use deliberate non-linear easing (`power2/3` or calibrated springs — never linear), cinematic caption entrance and exit animations, camera pans or zooms, cursor interactions, SVG Bezier draws, floating badges, and subtle 3D tilt or Z-elevation layers.
4. **Build and Sync Scenes**: Assemble each beat in sequence with clear entry, focus, and exit states aligned to voiceover pacing or target frame counts. Keep active elements legible and avoid cluttering a frame with too many competing animations.
5. **Mandatory Self-Review (`> 9.00 / 10`) & Package for Reuse**: Run `analyze_video.py` (contact sheet, cut edges, flash/static/safe-zone/audio checks) and inspect every extracted frame. Evaluate all applicable categories across all **10 Mandatory Checking Parameters** using `video-editing/references/AI-video-review-prompt.txt` and lock with `score_review.py lock` & `verify`. **Deliver only when overall score is strictly `> 9.00 / 10` (`9.01+`, zero critical errors, complete inspection, valid SHA-256 lock); `9.00/10` or below requires fixing, re-rendering, and full re-inspection.** Save new successful patterns or analyzed demo videos into `references/videos/` and register them in `references/video-library.md`.

## Saving New Reference Videos

When the user shares a demo or inspiration video to save for future projects:

1. Extract temporary per-second contact sheets (`ffmpeg` `fps=1` + `tile=6x5`) and key transition frames into a scratch directory.
2. Catalog **only** the pure design and motion craft: visual surface/backdrop/lighting, palette & contrast tokens, UI frame layouts, transitions, camera pan/zooms, kinetic typography, 3D/depth layering, and time-space pacing.
3. **Never save** source file paths or filenames, company/brand/product names, story/business context, or raw video resolution/aspect-ratio metadata—every entry must be pure, context-free visual design and motion knowledge.
4. Save the self-contained design breakdown as `references/videos/NN-<design-slug>.md` (next sequential ID) and register it in [references/video-library.md](references/video-library.md).
5. Promote any broadly reusable archetypes or transition recipes into [references/reusable-patterns.md](references/reusable-patterns.md).

## Gotchas

- Avoid hardcoding arbitrary CSS delays when frame-accurate timing or voiceover sync is required; tie motion phases to explicit timestamps or frame indices.
- Do not let decorative 3D tilts, floating badges, or background motion obscure core UI text or calls to action.
- Keep visual palette, corner radii, and motion feel consistent across scenes so transitions feel like one cohesive system rather than disconnected clips.