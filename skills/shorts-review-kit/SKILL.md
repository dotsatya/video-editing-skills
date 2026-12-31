---
name: shorts-review-kit
description: Use when creating, analyzing, or QA-checking vertical short-form videos (YouTube Shorts, Reels, TikTok, micro-vlogs, or faceless-shorts), especially to measure 9:16 platform safe zones, 360px mobile caption readability, hook pacing, batch reference scanning, and enforce the >9.00/10 gate before delivery.
---

# Shorts & Vertical Micro-Video Analysis Toolkit

Use [15 · Ember iris](../motion-frames-explainer/references/videos/15-ember-iris.md) as the primary motion graphics reference for Adam, After Effects–style graphics, kinetic type and animated UI. Apply it to motion passages first unless the brief specifies a different treatment. Compare the aperture handoff, text contrast, UI response and sound contact frames. Verify the full export using the existing review and approval lock.

For general editorial work and **any non-character AI Short**, read [14 · Ink and ivory](../motion-frames-explainer/references/videos/14-ink-and-ivory.md) and [10 · Obsidian grid](../motion-frames-explainer/references/videos/10-obsidian-blueprint-code-reel.md). Use `14` as the all-time primary reference for premium Shorts, video posts and explainers. Default to its dark treatment for dark luxury. Use `10` for the second look or a restrained technical demo. Record the choice before designing. Verify the highlighted glyphs, reading hold, chosen caption weight and any app overlays at phone size.

Dedicated visual, pacing, safe-zone, batch-scanning, and audio QA toolkit for `9:16` (and `4:5` / `1:1`) vertical videos, Reels, TikToks, micro-vlogs, and `faceless-shorts` renders.

## Creative & Readability Standards for Shorts

- **Frame 0 Hook Cover:** Open on a composed, high-contrast visual frame (`frame_0000.png` never black or blank); establish hook visually and verbally inside the first `1.5–2.0 s`.
- **9:16 Platform Safe Zones (`1080x1920`):**
  - Keep top `13%` (`y < 250`) clear of critical text (status bar / back / search chrome).
  - Keep bottom `24%` (`y > 1459`) clear of essential captions/CTAs (account handle, description, audio pill).
  - Keep right `15%` (`x > 918`) clear of like/comment/share/remix buttons, and left `5%` (`x < 54`) padded cleanly.
- **Typography & Keyword Craft:**
  - Use slightly bold typography (`600–700` weight for `14`, reflective heavy caps for `15`, lighter legible weight for `10`) with selective *italic* contrast on emphasized phrases.
  - Highlight at most 1 intentional keyword per caption chunk using a crisp accent color or pill wipe.
  - Animate caption entrance and exit cleanly (cubic/spring pop-in + clean exit; never abrupt raw cuts).
  - Minimum readable mobile font floor: `>= 2.6%` of short side (`>= 28px` on `1080px` width; caption display chunks typically `54–150px` so text reads cleanly at `360px` phone width).
- **Cut Cadence & Audio:** Visual beat change every `1.5–3.5 s` with zero dead static stretches `> 3.0 s`; voice mastered clearly (`-11 to -18 LUFS`) with zero clipping (`peak <= -1.0 dBFS`).

## Mandatory Shorts QA Workflow

1. **Run automated Shorts audit & safe-zone visualizer:**
   ```bash
   python scripts/shorts_audit.py path/to/short.mp4 --out shorts_qa --platform shorts
   ```
   *(Supports `--platform shorts|reels|tiktok|feed_4_5` and optional `--layout layout.json`.)*
2. **Inspect visual sheets:**
   - Open `shorts_qa/shorts_safezone_sheet.jpg` — red shaded bands show exact platform UI obstructions; verify every caption, pill, label, and face stays cleanly inside the green box.
   - Open `shorts_qa/frame_0000.png`, `shorts_qa/contact_sheet.jpg`, and `shorts_qa/cuts/*.jpg`.
3. **Run 10-category scoring & SHA-256 lock (`video-editing` gate):**
   - Evaluate all applicable categories (`story_accuracy`, `character_consistency`, `anatomy_expressions`, `animation_motion`, `physics_realism`, `background_transitions`, `cinematography`, `visual_quality`, `typography_graphics`, `audio_quality`).
   - Run `score.py --require-pass` (or `score_review.py lock` & `verify`) from `video-editing/scripts/`.
   - **Only deliver if unrounded `overall_score > 9.00` (e.g. `9.01+`, `9.5`, `10.0`), zero critical errors, complete frame/audio/safe-zone inspection, and exact SHA-256 verification passes.**
   - `9.00/10` or below, incomplete inspection, any critical error, or any post-review edit/transcode requires fixing and repeating the full audit.

## Batch Reference Scanning & Example Study

- **17-Link Reference Index:** [references/sources.csv](references/sources.csv) (`E01–E06` general, `M01–M11` motion graphics; never infer visual details from an unreviewed URL).
- **Batch Scanner (`scripts/batch.py`):** Scans locally available reference clips (`E01.mp4..M11.mp4` or `[youtube_id]`) using `video-editing/scripts/inspect_video.py`:
  ```bash
  python scripts/batch.py /path/to/clips /path/to/new-review --ocr
  ```
- **Worked Study (`example/`):** Includes [example/analysis.md](example/analysis.md), [example/watch.py](example/watch.py), `example/frames.csv`, `example/scenes.png`, and `example/captions.png`.
