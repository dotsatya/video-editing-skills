# video-editing-skills

Portable **AI Video Editing, Motion Graphics, 3D & Code-to-Video** setup for **Antigravity** (and compatible AI coding agents like Claude Code, Codex, and Cursor).

> **Scope:** Strictly **video editing, motion graphics, 3D video, and audio/transcription** tools only. Frontend web design skills live separately in [`frontend-design-skills`](https://github.com/dotsatya/frontend-design-skills).

---

## Quick Start

### Option A — Paste to Your AI Agent (Easiest)

Paste this prompt directly into Antigravity (or your coding agent):

```text
Clone https://github.com/dotsatya/video-editing-skills.git into a temporary or scratch folder, follow INSTALL_PROMPT.md, and install all video rules, skills, video-use, and MCP servers globally on my machine. Then tell me which Antigravity Marketplace plugins and CLI tools to install.
```

### Option B — One-Command Install

Requires **Git** and **Node.js (v18+)**.

**Windows (PowerShell):**
```powershell
git clone https://github.com/dotsatya/video-editing-skills.git
cd video-editing-skills
.\scripts\install.ps1
```

**macOS / Linux (Bash):**
```bash
git clone https://github.com/dotsatya/video-editing-skills.git
cd video-editing-skills
chmod +x scripts/install.sh
./scripts/install.sh
```

*(Pass `-InstallCliTools` on Windows or `--install-cli-tools` on macOS/Linux to also install `@hyperframes/cli`, `@remotion/cli`, and `remotion` globally via `npm`.)*

---

## What Is Included vs. Installed After Setup

| Badge | Meaning |
| :--- | :--- |
| **Included in Repo** | Stored directly inside this repository (`rules/`, `skills/`) and copied to `~/.gemini/` + `~/.agents/skills/` |
| **Auto-Installed** | Cloned or downloaded automatically when you run `install.ps1` / `install.sh` (from `manifests/`) |
| **Optional / Manual** | Requires your own API key, local repo build, GPU/Python install, or Antigravity Marketplace click |

---

## At-a-Glance Guide: What Each Thing Does & When It Runs

| Component | Trigger Mode | What It Does |
| :--- | :--- | :--- |
| **`rules/video-creation-skills.md`** | **Always-On** | Enforces the mandatory `> 9.00/10` frame-by-frame delivery gate, SHA-256 approval lock, 10 quality parameters, 12 creative/typography/safe-zone standards, `01–13` design systems, and Always-On Perplexity research (+ fallback) |
| **`video-editing` + `shorts-review-kit`** | **Mandatory QA & Shorts Gate** | Frame-by-frame analyzer (`analyze_video.py`), 9:16 safe-zone visualizer (`shorts_audit.py`), independent critic prompt (`AI-video-review-prompt.txt`), strict `> 9.00/10` scorer & SHA-256 lock (`score_review.py`) |
| **`motion-frames-explainer` (`01–13` + cinematography + audio)** | **Always Applied** | Provides 13 complete visual/motion design systems, talking-head lighting/expression rules, and `155–185 WPM` voice + ducked music + `4.8–6.0 onsets/s` micro-SFX blueprints |
| **`hyperframes`, `video-use`, `shot-director`, `still-to-film`, `edit`, `script-and-audio`** | **Core Video Tools** | Code-to-MP4 rendering, conversational FFmpeg editing, 22 camera moves, 2.5D depth-parallax from stills, beat scripts & loudness QA |
| **`watch`, `rea-video`, `reverse-any-video`, `reanimate`** | **Reference & Cloning** | Inspects reference videos/URLs, breaks down shots/audio/OCR, and runs `/reanimate` frame-by-frame ditto copies or enhanced remakes |
| **`brag` (`latent-spaces/brag`)** | **On-Demand (User-Triggered)** | Runs **only** when you explicitly ask to analyze a project's codebase and generate a launch/brag video (`/brag`) |
| **`higgsfield`, `perplexity`, `firecrawl`, `playwright`, `chrome-devtools`, `hyperframes` MCPs** | **Auto-Routed** | Plain words automatically pick the right MCP (AI video/B-roll, real-time research, URL scraping, browser/DevTools) |

### Contents
[1. Always-On Global Rule](#1-always-on-global-rule-included-in-repo--auto-loaded) · [2. Bundled Skills](#2-bundled-creator--cinematography-skills-included-in-repo--copied-globally) · [3. Video, Animation & 3D Skills](#3-video-animation--3d-skills-auto-installed-via-manifestsskillsjson) · [4. MCP Servers](#4-video-editing-mcp-servers) · [5. AI Video Plugins](#5-ai-video-generation-plugins-antigravity-marketplace--manifestsskillsjson) · [6B. `/reanimate` & Audio/Visual Blueprints](#6b-reanimate--high-craft-video-motion-transitions) · [Keywords](#keywords) · [7. Repo Layout](#7-repository-layout--maintainer-workflow)

---

## 1. Always-On Global Rule *(Included in Repo → Auto-Loaded)*

Loads automatically on **every video/motion prompt** so plain requests (e.g. *"edit this video"*, *"make a SaaS explainer"*, *"recreate this reel"*) **always apply** all analyzed design systems (`01–13`), cinematography/lighting/expression rules, real-human voice/music/SFX mastering blueprints, and installed CLI tools:

1. **`rules/video-creation-skills.md`** (`trigger: always_on`) — Routes across motion direction, reference video reverse-engineering, conversational FFmpeg editing, HyperFrames/Remotion rendering, Gemini video generation, 3D/WebGL, and installed GPU/audio utilities.

---

## 2. Bundled Creator & Cinematography Skills *(Included in Repo → Copied Globally)*

| # | Skill | Files | Purpose |
| :--- | :--- | :--- | :--- |
| 1 | `skills/video-editing` | 6 files | Unified video editing, 12 creative standards, AI review prompt, frame/audio analyzer, strict `> 9.00/10` scorer, SHA-256 lock, and 16 automated tests |
| 2 | `skills/shorts-review-kit` | 2 files | Vertical `9:16` Shorts/Reels/TikTok/micro-video QA toolkit & HUD safe-zone overlay visualizer (`shorts_audit.py`) |
| 3 | `skills/edit` | `SKILL.md` | Code-driven YouTube & reel editing from voiceover + assets (HyperFrames) with mandatory `> 9.00/10` QA |
| 4 | `skills/script-and-audio` | `SKILL.md` | Beat scripts, keyword/italic emphasis prep, word-level timing, pause tightening, and loudness/sync checks |
| 5 | `skills/motion-frames-explainer` | 18 files | SaaS UI motion explainers, `01–13` reverse-engineered reference design systems, cinematography/lighting/expression micro-details, and real-human audio/music/SFX blueprints |
| 6 | `skills/rea-video` | 14 files | Reverse-engineer any reference video shot-by-shot (filmed, AI, 3D, 2D, code), coordinate/typography measurement, OCR & remake gate |
| 7 | `skills/shot-director` | 9 files | Camera movement, framing, storyboards, shot lists, AI video cinematography & 10-parameter review |
| 8 | `skills/still-to-film` | 29 files | Animate still images with 2.5D depth-parallax, beat-grid animatics, film grading & SHA-256 delivery lock |

---

## 3. Video, Animation & 3D Skills *(Auto-Installed via `manifests/skills.json`)*

1. **HyperFrames Suite (`hyperframes`, `hyperframes-cli`, `hyperframes-registry`, `media-use`, `reverse-any-video`, `style-sampling`, `remotion-to-hyperframes`, `figma`, `slideshow`)** — *Auto-Installed*
   - **Use:** HTML/GSAP-to-MP4 video editor, ~450 ready-made registry blocks, media/audio mixing, and video recreation
   - **GitHub:** https://github.com/heygen-com/hyperframes
2. **Video-Use + Manim (`video-use` + bundled `manim-video`)** — *Auto-Cloned to `~/Developer/video-use` & Linked*
   - **Use:** Conversational FFmpeg/PIL video editor (transcript-driven cuts, color grading, overlays, subtitles, Manim math animations)
   - **GitHub:** https://github.com/browser-use/video-use
3. **Watch (`watch`)** — *Auto-Installed*
   - **Use:** Download/inspect reference videos (URL or local path) with extracted frames and transcripts
   - **GitHub:** https://github.com/bradautomates/claude-video
4. **Three.js & React Three Fiber (`threejs-fundamentals`, `threejs-geometry`, `threejs-materials`, `threejs-lighting`, `threejs-animation`, `threejs-shaders`, `threejs-postprocessing`, `threejs-textures`, `threejs-loaders`, `threejs-interaction`, `threejs-performance`, `threejs-asset-pipeline`, `threejs-react-three-fiber`)** — *Auto-Installed*
   - **Use:** 3D WebGL/WebGPU scenes, shaders, particles, and post-processing inside video compositions
   - **GitHub:** https://github.com/CloudAI-X/threejs-skills
5. **Web Motion & Choreography (`animate`, `choreograph`, `motion-framer`, `gsap-core`, `gsap-react`, `gsap-frameworks`, `gsap-timeline`, `gsap-scrolltrigger`, `gsap-plugins`, `gsap-utils`, `gsap-performance`)** — *Auto-Installed*
   - **Use:** Timing, easing, GSAP timelines, and Framer Motion choreography for HTML/React video compositions
   - **GitHub:** https://github.com/emilkowalski/skills · https://github.com/freshtechbro/claudedesignskills · https://github.com/greensock/gsap-skills
6. **Playwright Preview & QA (`webapp-testing`)** — *Auto-Installed*
   - **Use:** Visual frame/UI inspection and browser log debugging for HTML/React video renders
   - **GitHub:** https://github.com/anthropics/skills
7. **Reanimate (`reanimate`)** — *Auto-Installed (On-Demand)*
   - **Use:** Frame-by-frame reverse-engineering, analysis, ditto-copying, and enhanced recreation of reference videos, GIFs, Lotties, and web/3D animations (`/reanimate`) with Playwright & Bun verification
   - **GitHub:** https://github.com/NiazMorshed2007/reanimate
8. **Brag (`brag`)** — *Auto-Installed (On-Demand Only — User-Triggered)*
   - **Use:** Analyzes the current project's codebase and turns it into a short, shareable launch video via HyperFrames. **Triggered only when you explicitly ask** (e.g., `/brag` or *"make a video by analyzing this project's code"*).
   - **GitHub:** https://github.com/latent-spaces/brag

---

## 4. Video Editing MCP Servers

### Auto-Configured (`manifests/mcp-servers.json`)
Merged automatically into `~/.gemini/antigravity/mcp_config.json` (with `.bak` backup):

1. **HyperFrames Remote MCP (`hyperframes`)**
   - **Config:** `https://mcp.heygen.com/mcp/hyperframes/` *(requires OAuth/auth sign-in if used remotely)*
   - **Use:** Remote HyperFrames video generation and project workflows
2. **Higgsfield MCP (`higgsfield`)**
   - **Config:** `https://mcp.higgsfield.ai/mcp` *(OAuth sign-in)*
   - **Use:** 30+ AI image and video generation models connected at once
3. **Playwright MCP (`playwright`)** (`npx -y @playwright/mcp@latest`) & **Chrome DevTools MCP (`chrome-devtools`)** (`npx -y chrome-devtools-mcp@latest`)
   - **Use:** Browser automation, live HTML/React video frame inspection, and open Chrome debugging
4. **Perplexity MCP (`perplexity`)** — *Always-On (`PERPLEXITY_API_KEY`)*
   - **Use:** Real-time internet search and research for scripts, stats, and facts — no tab switching, zero fake data

### Optional MCP Templates (`manifests/mcp-servers.optional.json`)
Require local build, API key, or account auth — copy desired entries into `~/.gemini/antigravity/mcp_config.json`:

5. **Flow MCP (`flow`)**
   - **Config:** `node <HOME>/flow-mcp/dist/index.js`
   - **GitHub:** https://github.com/GTAI-1/flow-mcp
6. **Craze MCP (`craze`)**
   - **URL / Docs:** https://www.craze.ai/mcp · https://www.craze.ai/mcp#connect
7. **Firecrawl MCP (`firecrawl`)** (`FIRECRAWL_API_KEY`)
   - **Use:** Instant clean website content extraction for explainer scripts/assets

> **Automatic MCP Routing:** You never need to remember MCP names. Saying *"analyze/take content/data from this website [url]"* automatically uses **Firecrawl MCP**; *"search/research in real time"* uses **Perplexity MCP**; *"generate AI video/images"* uses **Higgsfield MCP**; and browser/DevTools tasks use **Playwright** / **Chrome DevTools MCP**.

---

## 5. AI Video Generation Plugins *(Antigravity Marketplace — `manifests/plugins.json`)*

1. **Gemini API (`antigravity-plugins-official/plugin/gemini-api`)**
   - **Included Skills:** `gemini-omni-flash-api` (Gemini Omni 1.2 Flash video generation/editing), `gemini-api-cli`, `gemini-api-dev`
   - **Use:** Generative video editing, text-to-video, image/video-referenced transitions, TTS, and multimodal video analysis

---

## 6. Global CLI Tools, Python Libraries & GPU Runtime (`manifests/cli-tools.json`)

*(Installed separately on your OS as needed; pass `--install-cli-tools` / `-InstallCliTools` to auto-install the npm CLIs.)*

### Core Media & Code-to-Video Engines
- **`ffmpeg` & `ffprobe`** (`Gyan.FFmpeg` via WinGet on Windows)
- **`@hyperframes/cli`** (`npm i -g @hyperframes/cli`)
- **`@remotion/cli` & `remotion`** (`npm i -g @remotion/cli remotion`)
- **`yt-dlp`** (via `uv` — video/audio downloading)
- **`moviepy`** (Python video compositing)

### GPU & ML Runtime *(Optional NVIDIA CUDA)*
- **CUDA PyTorch (`cu128`):** `torch`, `torchaudio`, `torchvision` (`https://download.pytorch.org/whl/cu128`) + `ctranslate2`

### Speech, Transcription, Subtitles, TTS & Audio AI
- **`openai-whisper`**, **`faster-whisper`**, **`whisperx`**, **`whisper-cpp`** (`%USERPROFILE%\Developer\tools\whisper-cpp\Release\whisper-cli.exe`)
- **`demucs`** (AI vocal/BGM stem separation)
- **`kokoro-onnx` + `soundfile`** (local neural TTS)
- **`noisereduce`**, **`librosa`**, **`srt`**, **`pysubs2`**

### Vision, Scene Detection & Automated Editing
- **`rea-video[ocr]`** (shot/OCR analysis CLI)
- **`scenedetect`** (PySceneDetect shot/scene splitting)
- **`auto-editor`** (automatic silence/motion jump-cutting)
- **`rembg[cpu,cli]`** (AI background removal)
- **`video-use` Python deps:** `requests`, `librosa`, `matplotlib`, `pillow`, `numpy`
- **Alight Motion Editor** *(reference workflow for XML/project export & motion recreation)*

---

## 6B. `/reanimate` & High-Craft Video Motion Transitions

### `/reanimate` Video Reverse-Engineering Workflow
When you invoke `/reanimate` with a reference video, screen recording, GIF, Lottie, or live URL, the agent combines `reanimate` + `watch` + `rea-video` + `reverse-any-video`:
- **Ditto Copy (`pixel-faithful` / `motion-faithful`):** Extracts frames, analyzes timing, easing, layout, and transitions frame by frame, rebuilds in code (`HyperFrames`, `Remotion`, `HTML/CSS`, `GSAP`, `Framer Motion`, `Three.js`), and runs `compare.ts` / `sheet.ts` / `easing.ts` verification loops until the output matches the reference.
- **Enhanced / Modified Remake (`mixed`):** Preserves the reverse-engineered structure, pacing, and motion fidelity while applying your requested modifications or visual/motion upgrades (custom branding, sharper 3D/shaders, smoother springs).

### High-Craft Video Motion & UI Transitions *(Applied in HyperFrames, Remotion & SaaS Explainers)*
- **Reference Design Systems (`skills/motion-frames-explainer/references/videos/01..13` + `cinematography-and-microdetails.md` + `audio-music-sfx-and-voice.md`):**
  - `01–02`: Fluted Sage Glass Modular UI · Halftone Newspaper Collage
  - `03–06`: Horizon Glow & Eclipse Morphs · Tilted 3D UI Cards & Locked DAW Sync · Dotted-Matrix Neon Growth Curve · Obsidian 3D Spatial Studio & Keycap Slams
  - `07–10`: Split-Screen Before/After & Rotoscoped Depth Type · Editorial Halftone Split-Portrait & Searchlight · Pastel Scrapbook Scrubber · Obsidian Blueprint & Tabular Odometers
  - `11–13`: Acid-Lime Dual-Polarity Wipes & Reactive Avatar · Iridescent Pastel Mesh & Live Parameter Gauges · Swiss Paper Essays, Solar Eclipse Chrome, 3D Screen-Portal Flythrough & Talking-Head Hybrid Cinematography (lighting, expressions, mic placement, film-burn whips, loudness targets)
  - **Audio, Music, SFX & Real-Human Voice (`audio-music-sfx-and-voice.md`):** `155–185 WPM` conversational cadence & beat-gap pauses, `85 Hz` HPF + `2.4–3.5 kHz` presence EQ, 4 BPM-matched music bed archetypes ducked `-14 to -18 dB` under voice, and `4.8–6.0 onsets/s` frame-locked subtle micro-SFX (clicks, typing, pops, whooshes, ticks, risers/sub-drops) with anti-fatigue pitch jitter.
- **Motion Graphics & Kinetic Typography:** **Number odometer** (rolling KPI/metric counters), **Text decode** (tech/AI title-card glyph reveals), **Checkmark draw** (SVG `stroke-dashoffset` step completions), **Dark mode wipe** (circular/diagonal light-to-dark scene reveals), **Carousel depth** (3D perspective feature showcases), **Velocity tilt** (dynamic card/device motion).
- **SaaS UI & Product Demo Beats:** **Search expand**, **Skeleton handoff**, **Tab pill glide**, **Toggle squash**, **Origin-aware menu**, **Button to progress**, **Toast stack**, **Avatar fan-out**, **Liquid heart**, **Delete collapse**.
- **Natural Prompt Auto-Mapping:** Plain words like *"professional"*, *"luxury"*, *"cinematic"*, *"SaaS demo"*, *"tech/AI"*, or *"clone/recreate"* automatically select the right transitions, 3D/motion skills, or `/reanimate` workflow per scene.

---

## Keywords

When you describe a video using normal, everyday words, the agent automatically selects the matching visual systems, UI transitions, camera/lighting rules, and audio/SFX blueprints below for each scene.

### When You Say: *"Make it professional / SaaS demo / product walkthrough"*
| Keyword | Description |
| :--- | :--- |
| **`motion-frames-explainer`** | Applies saved `01–13` SaaS visual systems, 3D/depth UI cards, safe zones, and frame-timed choreography. |
| **Tab pill glide** | Slides an active pill smoothly across tabs during feature-switching demo beats. |
| **Search expand** | Morphs a compact search icon/pill into a full prompt/search bar while typing. |
| **Skeleton handoff** | Crossfades loading skeleton bars cleanly into populated UI cards without layout jump. |
| **Origin-aware menu** | Opens dropdowns/popovers directly from the clicked button anchor (`transform-origin`). |
| **Button to progress** | Morphs a clicked CTA button into a live loading/progress ring and completion state. |
| **Checkmark draw** | Animates an SVG `stroke-dashoffset` checkmark stroke on completed workflow steps. |
| **Toast stack** | Stacks notification cards with depth scaling and spring collapse during alert beats. |
| **Toggle squash** | Adds a springy squash-and-stretch detent when toggling settings on screen. |
| **Delete collapse** | Smoothly collapses removed list rows so remaining items glide into place. |

### When You Say: *"Make it more premium / luxury / cinematic / brand film / 3D"*
| Keyword | Description |
| :--- | :--- |
| **`shot-director`** | Enforces sealed camera moves (push, dolly, crane, orbit), scale references, and beat-grid pacing. |
| **`threejs-*` & `still-to-film`** | Builds procedural 3D/WebGL scenes or 2.5D depth-parallax camera moves from still plates. |
| **`45° Key + Warm Lamp + LED Rim`** | Applies 3-point studio lighting, shallow DoF, hook lean-in posture, and unobstructed mic placement. |
| **Carousel depth** | Showcases feature/device slides with 3D perspective, scale, and blur depth falloff. |
| **Velocity tilt** | Tilts device frames and UI cards dynamically with camera/motion velocity. |
| **Dark mode wipe** | Reveals light-to-dark scene transitions via circular/diagonal `clip-path` wipes. |
| **Avatar fan-out** | Fans stacked team/creator avatars outward in a staggered arc on social-proof beats. |
| **Liquid heart** | Adds a fluid SVG/particle burst and elastic scale pop on reaction/like overlays. |

### When You Say: *"Tech / AI / stats / KPI / explainer"*
| Keyword | Description |
| :--- | :--- |
| **Number odometer** | Rolls vertical `tabular-nums` digits for live KPIs, star counters, pricing, and revenue reveals. |
| **Text decode** | Scrambles characters glyph-by-glyph into tech/AI title cards and terminal labels. |
| **HyperFrames / Remotion / Manim** | Renders code-driven motion graphics, SVG Bezier flows, and mathematical diagrams at `24–30 fps`. |
| **Real-Human Voice & Micro-SFX** | Masters `155–185 WPM` voice (`85 Hz` HPF + presence EQ), `-14 to -18 dB` ducked music, and `4.8–6.0 onsets/s` frame-locked micro-SFX at `-11 to -18 LUFS`. |

### When You Say: *"Clone / ditto copy / recreate / make it better"*
| Keyword | Description |
| :--- | :--- |
| **`/reanimate` (`reanimate`)** | Extracts frames, analyzes timing/easing/layout/audio, and verifies frame-by-frame (`compare.ts`, `sheet.ts`, `easing.ts`). |
| **`watch` + `rea-video` + `reverse-any-video`** | Breaks down shots, camera angles, lighting, OCR, and SFX to produce a **Ditto Copy** or an **Enhanced Remake** with your modifications. |

### When You Say: *"Make a launch video from this project's code"* or *"`/brag`"*
| Keyword | Description |
| :--- | :--- |
| **`/brag` (`brag`)** | **On-Demand Only:** Reads the current project's codebase directly and renders a short launch video via HyperFrames. |

---

## 7. Repository Layout & Maintainer Workflow

```text
video-editing-skills/
├── README.md
├── INSTALL_PROMPT.md                  # Copy-paste instructions & checklist for AI agents
├── docs/
│   └── Video-editing-changes.md       # Summary of >9.00/10 gate, 10 parameters & creative craft
├── rules/
│   └── video-creation-skills.md       # Always-on global video rule
├── skills/                            # Bundled custom/local video skills
│   ├── video-editing/                 # Core QA gate, AI review prompt, scripts & 16 tests
│   ├── shorts-review-kit/             # 9:16 Shorts/Reels/TikTok safe-zone audit toolkit
│   ├── edit/
│   ├── script-and-audio/
│   ├── motion-frames-explainer/
│   ├── rea-video/
│   ├── shot-director/
│   └── still-to-film/
├── manifests/
│   ├── skills.json                    # Local, git-cloned (video-use), & upstream skills
│   ├── plugins.json                   # Antigravity Marketplace plugins (gemini-api)
│   ├── mcp-servers.json               # Core video MCP servers (hyperframes)
│   ├── mcp-servers.optional.json      # Optional MCPs (flow, craze)
│   └── cli-tools.json                 # Global FFmpeg, Node, Python/uv & CUDA tools
└── scripts/
    ├── configure-video-skills.mjs     # Cross-platform installer core
    ├── install.ps1                    # Windows PowerShell entrypoint
    ├── install.sh                     # macOS/Linux bash entrypoint
    └── sync-from-local.ps1            # Maintainer helper: sync local edits back to repo
```

Whenever you update your local `~/.gemini/config/rules/video-creation-skills.md` or bundled video skills on Windows:

```powershell
cd path\to\video-editing-skills
.\scripts\sync-from-local.ps1
git add .
git commit -m "Update video editing rules and skills"
git push
```
