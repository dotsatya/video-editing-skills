# Video Editing Quality Gate & Skills Changelog

## 1. Mandatory Post-Render Quality Gate (`> 9.00 / 10`)

Every created, edited, re-encoded, or remade video must pass an independent frame-by-frame inspection across all applicable categories before delivery:

| Score / Condition | Action |
|---|---|
| `10 / 10` | Approve (lock SHA-256 & deliver exact reviewed file) |
| `9.5 / 10` | Approve if all checks pass |
| `9.01 / 10` | Approve if all checks pass |
| `9.00 / 10` | Fix and recheck (NOT strictly `> 9.00`) |
| Below `9 / 10` | Fix and recheck |
| Incomplete inspection | Withhold delivery |
| Any critical error | Withhold delivery |

**Approval Integrity Lock:** `score_review.py lock` binds approval to the exact file's SHA-256 hash and stream dimensions. Any edit, transcode, compression, audio adjustment, or re-mux invalidates previous approval and forces a complete re-inspection.

## 2. Ten Mandatory Checking Parameters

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

## 3. Creative & Technical Requirements

- Professional, luxurious, neat, and clean visual direction
- Slightly bold typography (`600–700`) with selective *italic* emphasis
- Intentional keyword highlighting and single-accent color discipline
- Cinematic caption entrance and exit animations
- Consistent fonts, spacing, alignment, and 3-tier hierarchy
- Premium motion graphics with deliberate non-linear easing
- Cinematic lighting and realistic camera movement
- Frame-by-frame reference analysis
- Exact text and graphics `(x, y, w, h)` bounding-box measurement
- Mobile readability (`>= 2.6%` short side / `360px` legible) and platform safe areas
- Automatic defect identification and timestamped correction instructions
- Mandatory self-review before delivery

## 4. Updated Rules, Skills, Prompts & Tooling

- `rules/video-creation-skills.md` — Always-on rule enforcing the `> 9.00/10` unrounded gate, 10 parameters, 12 creative requirements, primary `14 · Ink and ivory` & companion `10 · Obsidian grid`, and SHA-256 export verification
- `skills/video-editing/` — Unified video editing & mandatory QA skill (`references/style.md`, `references/scenes.md`, `references/quality.txt`, `references/AI-video-review-prompt.txt`), inspection & scoring tools (`scripts/inspect_video.py`, `scripts/score.py`, `scripts/track_region.py`, `scripts/video_review_core.py`, `scripts/analyze_video.py`, `scripts/score_review.py`), and `scripts/tests/test_video_review.py`
- `skills/microblogs/SKILL.md` — Dedicated post/thread/script-to-vertical-video adaptation skill aligned with `video-editing` and `14`/`10`
- `skills/shorts-review-kit/` — Vertical `9:16` Shorts/Reels/TikTok/micro-video QA toolkit (`scripts/shorts_audit.py` + safe-zone overlay visualizer) + local `faceless-shorts/SKILL.md` integration
- `skills/edit/SKILL.md`, `skills/motion-frames-explainer/` (including `14-ink-and-ivory.md` and expanded `10-obsidian-blueprint-code-reel.md`), `skills/rea-video/`, `skills/shot-director/`, `skills/script-and-audio/`, `skills/still-to-film/` — Updated with primary/companion references, `style.md`/`scenes.md`/`quality.txt`, exact safe-area/text measurement, and mandatory `> 9.00/10` self-review lock
