# Video Editing Workspace & Archive Organization

This repository (`video-editing-skills`) organizes all public-safe **rules**, **skills**, **reference guides**, **reverse-engineered analyses**, **frame/color/motion/sound CSV datasets**, and **verification tests** merged from the complete video-editing workspace archive.

> **Privacy Boundary:** Raw `.mp4` source videos, `.wav` extracted audio stems, raw extracted frame JPEGs (`5,838` frames), contact sheet JPEGs, and self-contained base64 HTML frame viewers are intentionally kept private on local disk outside GitHub (`README.md`, `skills/video-editing/SKILL.md`, and `tests/test_references.py`).

---

## 1. Public GitHub Repository & Global Skill Tree

| Domain | Location in Repo | Contents & Role |
| :--- | :--- | :--- |
| **Always-On Rules** | `rules/video-creation-skills.md` | Enforces **Reference `14` (Ink and ivory)** as the all-time primary reference for non-character AI videos, **Reference `15` (Ember iris)** as primary for motion graphics, **Reference `10` (Obsidian grid)** as quiet technical companion, mandatory `> 9.00/10` frame-by-frame review, 10 checking parameters, 12 creative requirements, and SHA-256 export locking. |
| **Core Editing & QA Skill** | `skills/video-editing/` | Unified workflow (`SKILL.md`), `style.md`, `scenes.md`, `quality.txt`, `AI-video-review-prompt.txt`, `sources.csv` (17-link reference index), `inspect_video.py`, `track_region.py`, `score.py`, `analyze_video.py`, `score_review.py`, and `scripts/tests/test_video_review.py` (18 tests). |
| **Shorts & Microblogs** | `skills/shorts-review-kit/`, `skills/microblogs/` | `9:16` platform safe-zone & HUD auditor (`shorts_audit.py`), local batch scanner (`batch.py`), `sources.csv` & `uploads.csv`, worked 270-frame `example/` study (`analysis.md`, `watch.py`, `frames.csv`, PNG overlays), and post/thread-to-video adaptation (`microblogs`). |
| **Motion, Script & Direction Skills** | `skills/motion-frames-explainer/`, `skills/edit/`, `skills/script-and-audio/`, `skills/rea-video/`, `skills/shot-director/`, `skills/still-to-film/` | `01–15` reverse-engineered reference design specs (`15-ember-iris.md`, `14-ink-and-ivory.md`, `10-obsidian-blueprint-code-reel.md`, `01..13`), After Effects layer patterns, talking-head lighting/expression specs, voice/audio mix blueprints, camera moves, and 2.5D still-to-film pipelines. |
| **Reverse-Engineered Analysis Docs** | `docs/` | `Reference-analysis.md` (129 beats, 5,838 frames across `15`, `14`, `10`), `Motion-graphics-analysis.md` (`15 · Ember iris` 44-beat study), `Measurement-methodology.md`, `Video-editing-changes.md`, and `Video-installation-audit.md`. |
| **Measured Datasets & Scripts** | `docs/measurements/` | Annotated beat maps (`10/14/15-beats.csv`), per-frame RGB deltas (`10/14/15-frames.csv`), caption/region boxes (`14-caption-samples.csv`, `10-region-samples.csv`), motion/color/sound tables (`15-color.csv`, `15-motion.csv`, `15-sound.csv`), `Readme.txt`, and `analysis-scripts/` helpers for `10`, `14`, and `15`. |
| **Verification Suites** | `tests/` + `skills/video-editing/scripts/tests/` | `tests/test_references.py` + `tests/test_review.py` (19 tests) and `test_video_review.py` (18 tests). |
| **Cross-Platform Installers** | `scripts/`, `manifests/` | `install.ps1`, `install.sh`, `configure-video-skills.mjs`, `sync-from-local.ps1`, and JSON manifests for skills, plugins, MCP servers, and CLI tools. |

---

## 2. Three Measured Reference Benchmarks (`15`, `14`, `10`)

| Reference | Style Role | Frame Rate | Total Frames | Editorial Beats | Duration | Loudness Profile |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **`15 · Ember iris`** | Primary **motion graphics** (`Adam`, AE layers, kinetic type, animated UI) | `60 fps` | `1,524` | `44` | `25.4 s` | `-17.9 LUFS`, `2.4 LU` |
| **`14 · Ink and ivory`** | All-time primary **non-character / editorial / premium** reference | `30 fps` | `1,866` | `51` | `62.2 s` | `-12.8 LUFS`, `2.7 LU`, `-1.3 dBFS` |
| **`10 · Obsidian grid`** | Quiet dark **technical walkthrough** / second reference | `60 fps` | `2,448` | `34` | `40.8 s` | `-15.2 LUFS`, `1.9 LU`, `-2.6 dBTP` |

---

## 3. Private Local Archive Folders (`New_video_zips` — Kept Off GitHub)

For offline inspection on Windows, the extracted workspace folders outside GitHub hold only private media, raw diagnostics, and redundant installer snapshots already superseded/merged into this repository:

| Archive Folder | Contents | Status in Repo |
| :--- | :--- | :--- |
| `02 — Original reference videos` | 3 source `.mp4` reference clips | Excluded intentionally (copyright/source media rule); fully measured in `docs/measurements/`. |
| `03a`, `03b` | `Adam-frame-viewer.html`, `Reference-frame-viewer.html` | Excluded intentionally (offline base64 media viewers, ~58 MB combined). |
| `04-Audio-and-scans` | Extracted `.wav` stems, 43 contact-sheet `.jpg`s, raw `Scanner/` outputs (`frames.csv` subset, candidate `shots.csv`), `Adam-ASUS.zip`, and measurement scripts | Measurement scripts & complete beat-annotated CSVs merged into `docs/measurements/`; raw `.wav`/`.jpg`s & raw filename `summary.json`s stay private. |
| `05-Adam`, `06a`, `06b`, `07a`, `07b`, `08-Grid-A`, `09-Grid-B` | `5,838` reduced-resolution JPEG frames across `15`, `14`, and `10` | Excluded intentionally (~176 MB source video frames). |
| `ASUS1`, `Complete rules, skills, analysis 2` | Platform installer scripts, rules, all 9 skills, analysis markdowns, CSVs, patches, verification logs, and nested ZIP bundles | All updated rules, skills, `15-ember-iris.md`, `shorts-review-kit` assets, docs, measurements, and tests merged into `video-editing-skills`. |
