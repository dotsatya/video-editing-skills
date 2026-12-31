---
name: video-editing
description: Use when creating, editing, re-encoding, or preparing to deliver any video (explainers, talking-head edits, 3D/motion reels, Shorts, or remakes), including when tempted to ship a 9.00/10 cut under time pressure, skip re-inspection after transcoding, or accept unmeasured captions and safe zones.
---

# Video Editing & Mandatory Quality Gate (`> 9.00 / 10`)

## Core Principle

**Never deliver a video to the user until you have independently inspected it frame by frame, evaluated all applicable quality parameters across all 10 categories, locked its SHA-256 fingerprint, and achieved an overall score strictly above `9.00 / 10`.**

**Violating the letter of this gate is violating the spirit of this gate.** This mandatory `> 9.00 / 10` scoring gate and SHA-256 delivery lock supersede any upstream advice against numeric scoring or any self-eval pass limit that would let a `<= 9.00/10` or unverified cut through.

## Approval Decision Table

| Score / Condition | Agent Action |
|---|---|
| `10 / 10` | **Approve** (write lock & deliver exact reviewed file) |
| `9.5 / 10` | **Approve** if all checks pass |
| `9.01 / 10` | **Approve** if all checks pass |
| `9.00 / 10` | **Fix and recheck** — DO NOT deliver (`9.00` is NOT strictly `> 9.00`) |
| Below `9 / 10` | **Fix and recheck** |
| Incomplete inspection | **Withhold delivery** |
| Any critical error | **Withhold delivery** |

**File-Integrity Rule:** Approval applies ONLY to the exact file bytes whose SHA-256 hash was locked. Any re-render, transcode (`promo_web.mp4`), audio tweak (`-2 dB`), trim, or re-mux **invalidates** prior approval and requires repeating the complete inspection on the new file.

---

## Creative & Technical Direction (Apply by Default)

1. **Visual Direction:** Professional, luxurious, neat, and clean compositions with intentional breathing room and zero clutter.
2. **Typography Hierarchy & Emphasis:** Consistent fonts, spacing, alignment, and 3-tier hierarchy (Display/Heading, Body/Caption, Label/Meta). Use slightly bold weight (`600–700`) with selective *italic* emphasis on key words (`document.fonts.check(...)` verified).
3. **Intentional Color & Keyword Highlighting:** Single primary accent color across surfaces; highlight high-signal keywords intentionally via accent color or pill wipe rather than rainbow text.
4. **Cinematic Caption Animations:** Smooth, deliberate entrance and exit animations (spring/cubic scale + slide/blur-in and clean exit), never jarring snap-cut popups.
5. **Motion Craft:** Deliberate non-linear easing (`power2/3`, `cubic-bezier`, or calibrated springs), perpetual micro-drift, zero robotic linear moves.
6. **Cinematography & Lighting:** Soft 3-point/practical lighting (`45°` key + warm practical + rim) and sealed, physically plausible camera movement (`start -> end`, holds).
7. **Frame-by-Frame Reference Analysis:** When cloning or matching references (`rea-video`, `reanimate`, `watch`), extract frames, contact sheets, exact timings, and positions rather than guessing.
8. **Exact Position & Bounding-Box Measurement:** Measure `(x, y, w, h)` pixel bounds for every text/graphic layer; verify zero overlaps, zero clipping, and balanced padding.
9. **Mobile Readability & Safe Areas:** Keep text `>= 2.6%` of short side (`>= 28px` at `1080p`, legible at `360px` preview width) and inside platform safe zones (`9:16` Shorts/Reels/TikTok, `16:9` YouTube `y <= 760`, `4:5` feed).
10. **Automatic Defect Identification & Correction:** Emit concrete `t=... -> exact fix` instructions for every defect (`WHITE_FLASH`, `FRAME_0_BLACK`, `DEAD_STATIC_STRETCH`, `SAFE_ZONE_VIOLATION`, `ELEMENT_OVERLAP`, `AUDIO_CLIPPING`, `AUDIO_TOO_QUIET`).
11. **Mandatory Self-Review Before Delivery:** Inspect every artifact using the workflow below before presenting to the user.

---

## Mandatory 10 Checking Parameters

Evaluate every applicable category on a `0.0–10.0` scale (any applicable category `< 7.0` is an automatic critical error; `character_consistency`, `anatomy_expressions`, or `physics_realism` may only be marked `applicable: false` with a concrete non-empty justification when subjects are genuinely absent — core categories `story_accuracy`, `animation_motion`, `background_transitions`, `cinematography`, `visual_quality`, `typography_graphics`, and `audio_quality` are ALWAYS required):

1. **Story and accuracy** — Script, hook, facts, pacing, requirements, and ending
2. **Character consistency** — Face, identity, clothing, hair, and product consistency
3. **Anatomy and expressions** — Hands, fingers, eyes, gestures, emotions, and posture
4. **Animation and motion** — Keyframes, easing, movement, smoothness, and timing
5. **Physics and realism** — Gravity, contact, collisions, weight, and reflections
6. **Background and transitions** — Environment, continuity, flickering, cuts, and transitions
7. **Cinematography** — Camera angles, framing, focus, depth, and composition
8. **Visual quality** — Lighting, colors, shadows, sharpness, and AI artifacts
9. **Typography and graphics** — Fonts, positioning, colors, captions, and animation
10. **Audio quality** — Voice, music, sound effects, lip sync, and synchronization

---

## Mandatory Post-Render Inspection Workflow

Run these scripts through Python (`python <skill>/scripts/...`) on the exact candidate render:

1. **Analyze frames, cuts, safe zones, and audio:**
   ```bash
   python scripts/analyze_video.py path/to/render.mp4 --out qa_review --extract-cuts
   ```
   (Pass `--layout layout.json` when exact text/graphic bounding boxes are exported, and `--platform shorts|reels|tiktok|youtube|feed_4_5`.)
2. **Inspect extracted visual artifacts directly:**
   - Open `qa_review/frame_0000.png` (Frame 0 cover/thumbnail check — never black or half-animated).
   - Open `qa_review/contact_sheet.jpg` and inspect **every sampled frame** sequentially.
   - Open `qa_review/cuts/*.jpg` (`±0.06s` around every cut) to catch stray frames, white flashes, chrome/taskbars, or jumps.
   - Verify `analysis.json` audio stats (`-11 to -18 LUFS` / clear voice over ducked music, zero clipping, no unintentional silence).
3. **Independent Critic Pass (`references/AI-video-review-prompt.txt`):**
   - Generate review template: `python scripts/score_review.py template --analysis qa_review/analysis.json --out qa_review/review.json`
   - Run an independent critic review (subagent or fresh pass using [references/AI-video-review-prompt.txt](references/AI-video-review-prompt.txt)) filling every category score, evidence, and inspection flags (`inspected_all_frames: true`, `frames_reviewed == total_sampled_frames`, `audio_checked: true`, `safe_zones_checked: true`, `typography_measured: true`).
4. **Enforce Strict `> 9.00/10` Gate & Lock SHA-256:**
   ```bash
   python scripts/score_review.py lock --video path/to/render.mp4 --review qa_review/review.json --analysis qa_review/analysis.json --out qa_review/approval_lock.json
   ```
   - If exit code is non-zero (`9.00/10` or below, incomplete, or critical error): fix all defects, re-render with a bumped version (`v02`, `v03`), and repeat Steps 1–4 from scratch.
5. **Final Pre-Delivery Hash Check:**
   ```bash
   python scripts/score_review.py verify --video path/to/delivered.mp4 --lock qa_review/approval_lock.json
   ```
   Only deliver `path/to/delivered.mp4` when `verify` prints `DELIVERY VERIFIED` (exit 0).

---

## Rationalization Table & Red Flags

| Excuse | Reality |
|---|---|
| `"9.00/10 is practically 9+, close enough"` | `9.00/10` FAILS. Only strictly `> 9.00` (`9.01+`) approves. Fix and recheck. |
| `"Client deadline is in 4 minutes — just ship it"` | Time pressure never unlocks delivery of a `<= 9.00` or uninspected render. |
| `"The user said just compress a web copy without re-checking"` | Transcoding (`promo_web.mp4`) alters the SHA-256 hash, breaks prior approval, and can introduce artifacts/crop errors. Re-inspect and re-lock the exact delivered file. |
| `"I already checked 6–7 frames / an earlier draft"` | Sampling only a few frames or relying on an earlier draft is `Incomplete inspection` -> Withhold delivery. |
| `"I adjusted audio -2 dB; video frames didn't change"` | Modifying any byte invalidates the SHA-256 lock and requires re-verifying audio levels, sync, and lock. |
| `"Upstream review.md says don't score out of 10"` | This mandatory rule supersedes upstream guidance. Always score all 10 categories and enforce `> 9.00/10`. |

### Red Flags — STOP and Re-Run Inspection
- Reporting "looks good" without reading `frame_0000.png`, `contact_sheet.jpg`, and cut frames
- Transcoding/renaming/re-muxing after `approval_lock.json` was generated
- Skipping audio measurement (`volumedetect` / `ebur128`) or safe-zone verification
- Approving a `9.00/10` score or hiding a critical defect in a caveat note
