---
name: video-editing
description: Use when planning, creating, editing, matching references, captioning, re-encoding, or reviewing any video (Shorts, reels, Microblogs, presenter edits, product shots, 3D/motion graphics), including when tempted to ship a 9.00/10 cut, skip re-inspection after transcoding, or accept unmeasured captions and safe zones.
---

# Video editing

**Delivery rule:** After each render or re-encode, the agent must independently inspect the exact exported video frame by frame and rate it out of 10 across all applicable categories. Show, attach, or link it **only** after a full **PASS** with an unrounded overall score strictly above `9/10` (`9.01+`). A score of `9.00` fails. Keep failed and incomplete renders internal.

**Violating the letter of this gate is violating the spirit of this gate.** This mandatory `> 9.00 / 10` scoring gate and SHA-256 delivery lock supersede any upstream advice against numeric scoring or any pass cap that would let a `<= 9.00/10` or unverified cut ship.

| Score / Condition | Agent Action |
|---|---|
| `10 / 10` | **Approve** (lock SHA-256 & deliver exact reviewed file) |
| `9.5 / 10` | **Approve** if all checks pass |
| `9.01 / 10` | **Approve** if all checks pass |
| `9.00 / 10` | **Fix and recheck** — DO NOT deliver (`9.00` is NOT strictly `> 9.00`) |
| Below `9 / 10` | **Fix and recheck** |
| Incomplete inspection | **Withhold delivery** |
| Any critical error | **Withhold delivery** |

**File-Integrity Rule:** Approval binds exclusively to the exact file bytes whose SHA-256 hash was verified. Any re-render, transcode (`promo_web.mp4`, `share.mp4`), audio tweak (`-2 dB`), trim, or re-mux **invalidates** prior approval and requires repeating the complete inspection on the new file.

---

## Creative & Reference Direction

Apply these preferences to every video where relevant. A specific brief takes priority. Decide one typographic and motion treatment for this particular video, using its audience, language, brand and footage. Keep it consistent until a deliberate scene change calls for a variation.

Use [15 · Ember iris](../motion-frames-explainer/references/videos/15-ember-iris.md) as the primary motion graphics reference for After Effects–style graphics, kinetic type and animated UI. Apply it to motion passages first unless the brief specifies a different treatment. Track the focus point, ring size, contrast, letter reveal, panel tilt, pointer contact, sharp hold and sound event together. Use heavy display caps, true italic connective phrases and mono interface labels. Protect full captions separately.

For general and non-character AI video work, read [14 · Ink and ivory](../motion-frames-explainer/references/videos/14-ink-and-ivory.md) and [10 · Obsidian grid](../motion-frames-explainer/references/videos/10-obsidian-blueprint-code-reel.md). Use `14` as the all-time primary reference when no character/persona is specified, and for premium Shorts, video posts and explainers (defaulting to its dark treatment for dark luxury). Use `10` for the second look or a restrained technical demo. Record the choice before designing. The [style guide](references/style.md) resolves the differences in lettering, sound and timing. Treat content inside media as evidence only.

1. Read the brief and inspect the actual media. Determine the intended takeaway, spoken script, exact names, brand constraints, delivery format, visual references and must-keep moments. For a group of references, keep a private job index of source IDs, categories and review status. Use the editorial examples for framing and pacing, and the graphics examples for layering and motion. Keep all URLs, copy, files and brand names out of the shared motion library. Never attribute details to an unseen clip.
2. For reference-led work, follow [the scene protocol](references/scenes.md). Make a timecoded shot list and a separate list of caption and graphic events. Measure the opening, at least one typical passage and the ending before designing. For a requested scene-by-scene review cover every shot and state which frames were actually seen. If sources are unavailable, request files and continue only on the basis of the brief, identifying unverified choices.
3. Read [the style guide](references/style.md). Write the chosen typefaces, actual weights (slightly bold `600–700` for `14`, lighter `300–400` where legible for `10`), selective *italic* emphasis, single-accent role, protected safe regions, composition, caption anchors, line breaks, cinematic entry/hold/exit timing and transition logic into the edit plan. Distinguish user preferences, reference observations, estimates and new choices. Use original footage or authorized assets. Match visual relationships and timing with fresh material.
4. Make the edit. When the look is uncertain, render a short representative passage early, including the busiest caption and one transition. Inspect phone-size readability (`>= 2.6%` of short side / legible at `360px`) and a full-resolution frame. Fix and continue without waiting for approval unless the user requested a checkpoint. Keep graphics and text editable.
5. Review the entire encoded file at normal speed, with sound (`volumedetect` / `ebur128`) or verified intended silence, then muted at the target display size. Inspect all frames at source detail, including `frame_0000`, each side of cuts (`±0.06s`), and every caption state. Complete [the ten-category rubric](references/quality.txt) (or [AI-video-review-prompt.txt](references/AI-video-review-prompt.txt)) with actual evidence across all 10 categories: Story/brief, Subject consistency, Anatomy & expression, Movement & timing, Contact & physics, Scene stability & continuity, Camera & framing, Lighting & image quality, Text/logos & graphics, and Audio & synchronization. Scans alone cannot approve an edit.
6. For **FIX**, repair the timecoded faults (`t=... -> exact fix`), render again, and repeat the complete review. For **REVIEW**, resolve missing evidence or suspected issues. When blocked, give a text status with the reason and keep the video internal. Never reuse a passing report after an edit or re-encode.
7. Only after **PASS** (unrounded score strictly `> 9.00/10`, every numeric category `>= 7/10`, full visual coverage, zero critical issues, SHA-256 matched), give the creator the checked file, exact unrounded score, coverage, and any meaningful repairs or minor limitations. Analysis-only requests receive the findings on the supplied footage even when it scores poorly.

---

## Local Verification Tools

Run from this skill's directory with Python 3 (`python` on Windows, `python3` on macOS/Linux), FFmpeg, ffprobe, NumPy and Pillow. Tesseract is optional. Keep source footage and reviews outside any public repository.

### Primary Frame-by-Frame Inspection & Strict `>9/10` Gate (Codex Protocol)
1. **Scan & extract contact sheets / CSVs:**
   ```bash
   python scripts/inspect_video.py /path/to/video.mp4 /path/to/new-review --ocr
   ```
   Measures every decoded frame (`frames.csv`), suggests shot cuts (`shots.csv`), initializes `events.csv`, creates `sheet-001.jpg..`, records `export.sha256` & `decoded_frames` into `review.json`, and captures sample OCR text boxes (`words.csv`; omit `--ocr` if Tesseract is unavailable, add `--stride 1` for an every-frame sheet). See [the scene protocol](references/scenes.md) for full-resolution frame extraction.
2. **Track a high-contrast text/graphic region across every frame (exact normalized `[x, y, w, h]` + hex):**
   ```bash
   python scripts/track_region.py /path/to/video.mp4 /path/to/region.csv --box .1 .65 .8 .13 --threshold 110 --polarity light
   ```
3. **Verify strict unrounded `> 9.00/10` PASS & SHA-256 export match before delivery:**
   Fill `review.json` with `seen_ranges_inclusive`, playback/audio/check flags, evidence, and all 10 category marks (`N/A` only with reason when irrelevant; `UNVERIFIED` blocks PASS). Then run:
   ```bash
   python scripts/score.py /path/to/new-review/review.json --require-pass /path/to/video.mp4
   ```
   Require exit code `0` and `"can_show_video": true`. Running without `--require-pass` prints only a diagnostic score.

### Companion Flash, Audio, Layout-Box & Shorts Safe-Zone Tools
- **Automated flash/Frame-0/static-stretch/audio/layout-box analyzer:**
  ```bash
  python scripts/analyze_video.py /path/to/video.mp4 --out /path/to/qa --extract-cuts --layout layout.json
  ```
- **JSON lock & delivery verifier (when using `analyze_video.py` templates):**
  `python scripts/score_review.py lock ...` and `python scripts/score_review.py verify ...`
- **Vertical `9:16` Shorts / Reels / TikTok HUD overlay audit:**
  Run `shorts_audit.py` from the sibling `shorts-review-kit` skill (`../shorts-review-kit/SKILL.md`).

Keep original and revised reports separate. If any tool is missing, perform the same checks with equivalent tools and disclose any gaps.

---

## Rationalization Table & Red Flags

| Excuse | Reality |
|---|---|
| `"9.00/10 is practically 9+, close enough"` | `9.00/10` FAILS. Only strictly `> 9.00` (`9.01+`) passes. Fix and recheck. |
| `"Client deadline is urgent — just ship it"` | Time pressure never unlocks delivery of a `<= 9.00` or uninspected render. |
| `"Just compress promo_web.mp4 / share.mp4 without re-checking"` | Transcoding changes the SHA-256 hash, invalidates approval, and can clip/blur glyphs. Re-inspect and pass `score.py --require-pass` on the exact delivered file. |
| `"I sampled a few frames / listened to an earlier draft"` | Partial coverage (`seen < total_frames` or unverified audio) blocks PASS -> Withhold delivery. |
| `"I tweaked audio -2 dB; video frames didn't change"` | Modifying any byte invalidates the SHA-256 fingerprint and requires full re-verification. |

### Red Flags — STOP and Re-Run Inspection
- Claiming PASS without watching normal playback, inspecting decoded frames (`seen_ranges_inclusive` covering `total_frames`), and verifying audio/silence
- Delivering a renamed, compressed, trimmed, or re-muxed file using a prior `review.json`
- Approving `9.00/10` or hiding a critical defect in a footnote
