# Agent Installation Guide (`video-editing-skills`)

If a user gives you this repository (`https://github.com/dotsatya/video-editing-skills.git`) and asks you to set up their video editing rules, skills, `video-use`, MCP servers, and CLI tools, follow these steps:

## 1. Run the Installer Script

From the root of the cloned `video-editing-skills` repository:

- **Windows (PowerShell):**
  ```powershell
  .\scripts\install.ps1
  ```
- **macOS / Linux:**
  ```bash
  chmod +x ./scripts/install.sh && ./scripts/install.sh
  ```

This automatically:
1. Installs `rules/video-creation-skills.md` to `~/.gemini/config/rules/video-creation-skills.md` (`trigger: always_on`).
2. Installs bundled local video skills (`video-editing`, `microblogs`, `shorts-review-kit`, `edit`, `script-and-audio`, `motion-frames-explainer`, `rea-video`, `shot-director`, `still-to-film`) to `~/.gemini/config/skills/` and `~/.agents/skills/`.
3. Clones `https://github.com/browser-use/video-use.git` to `~/Developer/video-use` and links it into `~/.gemini/config/skills/video-use` and `~/.agents/skills/video-use`.
4. Installs all upstream skills listed in `manifests/skills.json` globally via `npx --yes skills add <source> --skill ... -g -y`.
5. Merges `manifests/mcp-servers.json` (`hyperframes`) into `~/.gemini/antigravity/mcp_config.json`.

## 2. Enable Recommended Antigravity Plugin

Read `manifests/plugins.json`. Ensure the **Gemini API** plugin (`antigravity-plugins-official/plugin/gemini-api`) is installed/enabled in Antigravity so `gemini-omni-flash-api`, `gemini-api-cli`, and `gemini-api-dev` are available.

## 3. Optional CLI & Python/GPU Tools

Read `manifests/cli-tools.json` and install any needed global CLIs (`ffmpeg`, `@hyperframes/cli`, `@remotion/cli`, `yt-dlp`, `whisper`, `faster-whisper`, `whisperx`, `demucs`, `rea-video[ocr]`, `scenedetect`, `auto-editor`, `rembg`, etc.) if not already present on the machine.
