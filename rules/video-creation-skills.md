---
trigger: always_on
description: Always combine all installed global video, motion, 3D, HyperFrames, Remotion, and AI video editing skills & CLI tools when creating or editing videos.
---

# Video, Motion & 3D Creation Rule

Whenever the user asks to create, plan, animate, edit, analyze, or render **any video** (motion graphics, SaaS explainers, 3D visuals, product demos, promos, reels, Shorts, talking-head edits, or decks), **ALWAYS apply the Mandatory Post-Render Quality Gate (`> 9.00/10`), Creative Standards, and every analyzed visual, motion, cinematography, and audio blueprint** alongside all relevant global skills installed on this machine (`~/.gemini/config/skills/` and `~/.agents/skills/`):

0. **MANDATORY POST-RENDER QUALITY GATE (`> 9.00 / 10`), 10 PARAMETERS & CREATIVE STANDARDS (NON-NEGOTIABLE):**
   - **Rule:** After creating, editing, or re-encoding **any** video, independently inspect the finished video **frame by frame** (`analyze_video.py` / `shorts_audit.py`), inspect `frame_0000.png`, `contact_sheet.jpg`, and cut-edge frames (`±0.06s`), measure audio (`volumedetect` / `ebur128`), evaluate all applicable parameters across the **10 Mandatory Categories** (via `video-editing/references/AI-video-review-prompt.txt`), and score out of 10 using `video-editing/scripts/score_review.py`.
   - **Strict Delivery Decision Table (Supersedes any upstream skill advice against scoring):**
     - `10 / 10` → **Approve** (lock SHA-256 & deliver exact reviewed file)
     - `9.5 / 10` → **Approve** if all checks pass
     - `9.01 / 10` → **Approve** if all checks pass
     - `9.00 / 10` → **Fix and recheck** *(DO NOT deliver — must be strictly `> 9.00`)*
     - `Below 9 / 10` → **Fix and recheck**
     - `Incomplete inspection` → **Withhold delivery**
     - `Any critical error` → **Withhold delivery**
   - **Approval Integrity Lock (`SHA-256`):** Approval binds exclusively to the reviewed file's exact SHA-256 hash (`score_review.py lock` & `verify`). Any edit, transcode, compression, trim, audio tweak, or re-mux **invalidates** previous approval and forces a complete re-inspection on the new file. Time pressure or "looks good enough" never overrides this gate.
   - **10 Mandatory Checking Parameters:**
     1. **Story and accuracy** (script, hook, facts, pacing, requirements, ending)
     2. **Character consistency** (face, identity, clothing, hair, product consistency)
     3. **Anatomy and expressions** (hands, fingers, eyes, gestures, emotions, posture)
     4. **Animation and motion** (keyframes, easing, movement, smoothness, timing)
     5. **Physics and realism** (gravity, contact, collisions, weight, reflections)
     6. **Background and transitions** (environment, continuity, flickering, cuts, transitions)
     7. **Cinematography** (camera angles, framing, focus, depth, composition)
     8. **Visual quality** (lighting, colors, shadows, sharpness, AI artifacts)
     9. **Typography and graphics** (fonts, positioning, colors, captions, animation)
     10. **Audio quality** (voice, music, sound effects, lip sync, synchronization)
   - **12 Mandatory Creative & Measurement Requirements (Default Craft):**
     - Professional, luxurious, neat, and clean visual direction.
     - Slightly bold typography (`600–700`) with selective *italic* emphasis.
     - Intentional keyword highlighting and disciplined single-accent color.
     - Cinematic caption entrance and exit animations (no abrupt unstyled snaps).
     - Consistent fonts (`document.fonts.check` verified), spacing, alignment, and 3-tier hierarchy.
     - Premium motion graphics with deliberate non-linear easing (`power2/3`, springs).
     - Cinematic lighting and realistic camera movement (`start -> end`, holds).
     - Frame-by-frame reference analysis + exact text/graphics `(x, y, w, h)` position measurement.
     - Mobile readability (`>= 2.6%` of short side / `>= 28px` at 1080p, crisp at 360px preview) and platform safe areas (`9:16` Shorts/Reels/TikTok, `16:9` YouTube `y <= 760`, `4:5` feed).
     - Automatic defect identification & timestamped correction instructions + mandatory self-review (`video-editing` & `shorts-review-kit`) before delivery.

1. **Mandatory Always-Applied Video Blueprints (`motion-frames-explainer` + `shot-director`):**
   - **Always read and apply** `motion-frames-explainer` (`SKILL.md`, `references/video-library.md` entries `01–13`, `references/reusable-patterns.md`, `references/cinematography-and-microdetails.md`, and `references/audio-music-sfx-and-voice.md`) on **every** video build—never generate generic static slideshows, flat AI voiceovers, or unstyled cuts.
   - **Visual & Motion Craft (Always Applied):** Select/mix matching design systems from `01–13` (surfaces, typography hierarchies, safe zones, 3D card/window perspective, kinetic text/captions, perpetual micro-drift, and zero dead frames).
   - **Cinematography, Lighting & Expressions (Always Applied):** Apply `cinematography-and-microdetails.md` + `shot-director` rules (`45°` key + warm practical + LED-tube rim, hook lean-in posture, micro-expressions, unobstructed mic placement, rotoscoped behind-subject echo type, and film-burn/portal/wipe transitions).
   - **Audio, Music, SFX & Real-Human Voice (Always Applied):** Apply `audio-music-sfx-and-voice.md` on every video (`155–185 WPM` conversational cadence with pre-punchline micro-pauses, `85 Hz` HPF + presence EQ, BPM-matched music ducked `-14 to -18 dB` under voice, frame-locked subtle micro-SFX at `4.8–6.0 onsets/s` with pitch variation, and `-11 to -18 LUFS` mastered output verified via `volumedetect`).
   - Read `still-to-film` when animating still images with 2.5D depth-parallax, beat-grid animatics, or film-style grading/QA; check `design-system` and `about-me` (if creator brand files exist or are needed) for consistent brand colors, typography, and voice.

2. **Reference Video Analysis & Reverse-Engineering (`/reanimate` & Video Cloning):**
   - Use `watch` to inspect reference videos (URL or local path) and extract frames/transcripts.
   - Use `rea-video` (and `reverse-any-video` / `style-sampling` when rebuilding in HyperFrames) to break down shots, overlays, audio/SFX timing, and replication steps.
   - Use `reanimate` whenever the user invokes `/reanimate` or provides a reference video/GIF/Lottie/URL to reverse-engineer and rebuild:
     - **Ditto Copy (`pixel-faithful` / `motion-faithful`):** Extract frames, analyze timing, easing, layout, and transitions frame-by-frame, rebuild in code (`HyperFrames`, `Remotion`, `HTML/CSS`, `GSAP`, `Framer Motion`, `Three.js`), and run `compare.ts` / `sheet.ts` / `easing.ts` verification loops until the clone matches the reference.
     - **Enhanced / Modified Remake (`mixed`):** Keep the reverse-engineered structure, pacing, and motion fidelity intact while applying requested modifications or visual/motion upgrades (better typography, smoother springs, custom branding, sharper 3D/shaders), verifying that core cloned beats still match.

3. **Conversational / FFmpeg Video Editing, Shorts QA, Script & Audio Prep:**
   - Use `video-editing` (unified editing & mandatory `> 9.00/10` frame-by-frame review gate, `AI-video-review-prompt.txt`, `analyze_video.py`, `score_review.py`) and `shorts-review-kit` (`shorts_audit.py` + `faceless-shorts` when building/auditing vertical `9:16` Shorts/Reels/TikToks).
   - Use `video-use` (with its helpers at `~/Developer/video-use/helpers/` and bundled `skills/manim-video/SKILL.md` for mathematical/diagrammatic animations) for conversational talking-head/montage/tutorial editing, transcript-driven cutting, grading, overlay compositing, and subtitle burning.
   - Use `script-and-audio` and `edit` when starting from a topic, rough script, or creator voiceover (word-level timings, pause tightening, loudness normalization, and storyboarded code edits).

4. **HyperFrames & Remotion Code-to-Video Production:**
   - Read and follow `hyperframes`, `hyperframes-cli`, and `hyperframes-registry` (plus `references/types/3d.md` when 3D/generative visuals are involved). Reuse registry components before hand-building effects, transitions, charts, or overlays.
   - Use `media-use` for music, SFX, voiceover, avatars, generated media, cutouts, and audio mixing.
   - Use `figma`, `remotion-to-hyperframes`, or `slideshow` whenever the task calls for them; use global `remotion` (`@remotion/cli`) when React-based compositions are requested or fit the animation slot better.
   - **Codebase-to-Launch-Video (`brag` — On-Demand Only):** Load `brag` (`/brag`) **only** when the user explicitly asks to analyze a project's codebase and turn it into a launch/promo/brag video (e.g., *"/brag"*, *"analyze the code of this project and make a video"*). Do not trigger `brag` unless requested.
   - HyperFrames Remote MCP (`https://mcp.heygen.com/mcp/hyperframes/`) is configured in `~/.gemini/antigravity/mcp_config.json` (requires OAuth/auth sign-in if used remotely).

5. **AI Video Generation & Multimodal APIs (`gemini-api` plugin):**
   - Use `gemini-omni-flash-api` for generative video editing, text-to-video, image/video-referenced generation, transitions, and extensions (`gemini-omni-1.2-flash`), alongside `gemini-api-cli` and `gemini-api-dev` for media generation and multimodal video understanding.

6. **3D, WebGL/WebGPU & Web Motion Skills:**
   - Use the `threejs-*` skills (`threejs-fundamentals`, `threejs-geometry`, `threejs-materials`, `threejs-lighting`, `threejs-animation`, `threejs-shaders`, `threejs-postprocessing`, `threejs-textures`, `threejs-loaders`, `threejs-interaction`, `threejs-performance`, `threejs-asset-pipeline`, `threejs-react-three-fiber`) whenever 3D scenes, shaders, particles, or post-processing are part of a video.
   - Combine web motion skills (`animate`, `choreograph`, `motion-framer`, `gsap-*`) when building HTML/React-rendered video compositions.
   - Apply **High-Craft Video Motion & UI Transitions** in SaaS explainers, motion graphics, kinetic typography, and product demos (`HyperFrames` / `Remotion` / `motion-frames-explainer`):
     - *Motion Graphics & Kinetic Type:* **Number odometer** (rolling KPI/metric counters), **Text decode** (tech/AI title-card glyph reveals), **Checkmark draw** (SVG `stroke-dashoffset` step completions), **Dark mode wipe** (circular/diagonal light-to-dark scene reveals), **Carousel depth** (3D perspective feature showcases), **Velocity tilt** (dynamic card/device motion).
     - *SaaS UI & Product Demo Beats:* **Search expand**, **Skeleton handoff**, **Tab pill glide**, **Toggle squash**, **Origin-aware menu**, **Button to progress**, **Toast stack**, **Avatar fan-out**, **Liquid heart**, **Delete collapse**.
   - **Natural Prompt → Video Craft Auto-Mapping:** When the user uses normal words (*"professional"*, *"luxury"*, *"cinematic"*, *"SaaS demo"*, *"tech/AI"*, *"stats/KPI"*, *"clone/recreate"*), automatically map them to the right video craft per scene without requiring technical terms:
     - **"professional / SaaS demo / product walkthrough"** → `motion-frames-explainer` + `Tab pill glide`, `Search expand`, `Skeleton handoff`, `Origin-aware menu`, `Button to progress`, `Checkmark draw`, `Toast stack`
     - **"luxury / cinematic / brand film / 3D"** → `shot-director` + `threejs-*` + `Carousel depth`, `Velocity tilt`, `Dark mode wipe`, `Avatar fan-out`, `still-to-film` depth-parallax
     - **"tech / AI / metrics / explainer"** → `Number odometer` (KPIs/counters), `Text decode` (title cards), `HyperFrames` / `Remotion` / `manim-video`
     - **"clone / ditto copy / recreate / make it better"** → `/reanimate` (`reanimate` + `watch` + `rea-video` + `reverse-any-video`) with frame-by-frame verification
   - **Automatic Intent → MCP & Tool Routing (Zero Jargon Required):** Never ask the user to name an MCP server or tool. Automatically select the right MCP per task/scene:
     - **Always-On Real-Time Research (Perplexity MCP + Self-Research Fallback — Zero Fake Data):** For every video, script, explainer, or edit, **always use Perplexity MCP (`perplexity`)** to verify real-time facts, stats, trends, and references—never invent fake data. **Fallback:** If Perplexity MCP is unavailable or fails, the active agent MUST automatically research by itself (via built-in web search, Firecrawl, or `watch`/research) so every video starts with proper guidance, verified facts, and strong ideas.
     - *"Generate AI video/B-roll/images"* / *"Create 30+ model shots"* → **Higgsfield MCP (`higgsfield`)** (alongside `flow` / `gemini-omni-flash-api` when appropriate).
     - *"Analyze/pull content/data from this website [link/name]"* (e.g., for product explainer scripts/assets) → **Firecrawl MCP (`firecrawl`)**.
     - *"Search real-time info/trends/facts for this video"* → **Perplexity MCP (`perplexity`)**.
     - *"Test/record/automate browser UI"* or *"Inspect my open Chrome tab"* → **Playwright MCP (`playwright`)** / **Chrome DevTools MCP (`chrome-devtools`)**.
   - Check both `~/.gemini/config/skills/` and `~/.agents/skills/` for any other newly added video, 3D, or motion skills and incorporate all applicable capabilities together rather than relying on a single skill in isolation.

7. **Global Video & AI Editing Utilities Already Installed on This PC (Do Not Reinstall Duplicates):**
   - **Media, Download & Rendering:** `ffmpeg` & `ffprobe` (9.1 full build), `yt-dlp`, `hyperframes` (`@hyperframes/cli`), `remotion` (`@remotion/cli`), `moviepy` (Python).
   - **GPU & ML Runtime:** CUDA-enabled PyTorch (`torch 2.11.0+cu128`, `torchaudio`, `torchvision`) & `ctranslate2` with CUDA active on `NVIDIA GeForce RTX 3050 Laptop GPU`.
   - **Transcription, Subtitles, Voice & Audio AI:** `whisper` (`openai-whisper`), `faster-whisper` (CUDA-ready), `whisperx`, `whisper-cli` (`%USERPROFILE%\Developer\tools\whisper-cpp\Release\whisper-cli.exe`), `demucs` (AI vocal/BGM stem separation), `kokoro-onnx` + `soundfile` (local TTS fallback), `noisereduce`, `srt`, `pysubs2`.
   - **Vision, Scene Detection & Automated Editing:** `rea-video` (with `[ocr]`), `scenedetect` (PySceneDetect shot boundary detection), `auto-editor` (automatic silence/motion jump-cut editing), `rembg` (AI background removal), plus `video-use` Python dependencies (`librosa`, `numpy`, `pillow`, `matplotlib`, `requests`).
   - **GitHub Backup Repository:** `https://github.com/dotsatya/video-editing-skills`
