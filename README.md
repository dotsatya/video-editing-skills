# video-editing-skills

Portable **AI Video Editing, Motion Graphics, 3D & Code-to-Video** setup for **Antigravity** (and compatible AI coding agents like Claude Code, Codex, and Cursor).

Contains your always-on `video-creation-skills` rule, bundled creator/cinematography skills (`edit`, `script-and-audio`, `motion-frames-explainer`, `rea-video`, `shot-director`, `still-to-film`), upstream skill manifests (`HyperFrames`, `Watch`, `Three.js`, `GSAP`, `Motion`, `Playwright`), `video-use` setup, MCP server configs, and global CLI/GPU tool lists.

> **Scope:** Strictly **video editing, motion graphics, 3D video, and audio/transcription** tools only. Frontend web design skills live separately in [`frontend-design-skills`](https://github.com/dotsatya/frontend-design-skills).

---

## Option A — Paste to Your AI Agent (Easiest for Friends)

Copy this repo URL and paste the prompt below directly into Antigravity (or your coding agent):

```text
Clone https://github.com/dotsatya/video-editing-skills.git into a temporary or scratch folder, follow INSTALL_PROMPT.md, and install all video rules, skills, video-use, and MCP servers globally on my machine. Then tell me which Antigravity Marketplace plugins and CLI tools to install.
```

---

## Option B — One-Command Install

Requires **Git** and **Node.js (v18+)**.

### Windows (PowerShell)
```powershell
git clone https://github.com/dotsatya/video-editing-skills.git
cd video-editing-skills
.\scripts\install.ps1
```

### macOS / Linux (Bash)
```bash
git clone https://github.com/dotsatya/video-editing-skills.git
cd video-editing-skills
chmod +x scripts/install.sh
./scripts/install.sh
```

*(Pass `--install-cli-tools` / `-InstallCliTools` to also install `@hyperframes/cli`, `@remotion/cli`, and `remotion` globally via `npm`.)*

---

## What Is Included

| Category | Items | Source / Location |
| --- | --- | --- |
| **Always-On Rule** | `video-creation-skills.md` | `rules/video-creation-skills.md` → `~/.gemini/config/rules/` |
| **Bundled Local Skills** | `edit`, `script-and-audio`, `motion-frames-explainer`, `rea-video`, `shot-director`, `still-to-film` | `skills/` (copied to `~/.gemini/config/skills/` & `~/.agents/skills/`) |
| **HyperFrames Suite** | `hyperframes`, `hyperframes-cli`, `hyperframes-registry`, `media-use`, `reverse-any-video`, `style-sampling`, `remotion-to-hyperframes`, `figma`, `slideshow` | `heygen-com/hyperframes` + `hyperframes` MCP |
| **Video-Use + Manim** | `video-use` + bundled `manim-video` | `https://github.com/browser-use/video-use.git` → `~/Developer/video-use` |
| **Watch** | `watch` (URL/local video frames + transcript inspection) | `bradautomates/claude-video` |
| **3D & Motion Skills** | `threejs-*` (13 skills), `animate`, `choreograph`, `motion-framer`, `gsap-*` (8 skills), `webapp-testing` | `manifests/skills.json` |
| **Gemini Video API Plugin** | `gemini-omni-flash-api`, `gemini-api-cli`, `gemini-api-dev` | `antigravity-plugins-official/plugin/gemini-api` (`manifests/plugins.json`) |
| **MCP Servers** | `hyperframes` (core) + optional `flow` (`GTAI-1/flow-mcp`), `craze` (`craze.ai/mcp#connect`) | `manifests/mcp-servers.json` & `manifests/mcp-servers.optional.json` |
| **Global CLI & GPU Tools** | `ffmpeg`, `@hyperframes/cli`, `@remotion/cli`, `yt-dlp`, `moviepy`, CUDA PyTorch, `whisper` / `faster-whisper` / `whisperx` / `whisper-cpp`, `demucs`, `kokoro-onnx`, `rea-video[ocr]`, `scenedetect`, `auto-editor`, `rembg`, Alight Motion ref | `manifests/cli-tools.json` |

---

## Repository Layout

```text
video-editing-skills/
├── README.md
├── INSTALL_PROMPT.md                  # Copy-paste instructions & checklist for AI agents
├── rules/
│   └── video-creation-skills.md       # Always-on global video rule
├── skills/                            # Bundled custom/local video skills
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

---

## Updating This Repository (Maintainer Workflow)

```powershell
cd path\to\video-editing-skills
.\scripts\sync-from-local.ps1
git add .
git commit -m "Update video editing rules and skills"
git push
```
