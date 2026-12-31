#!/usr/bin/env node
/**
 * Cross-platform installer for dotsatya/video-editing-skills.
 * Installs video-creation-skills.md always-on rule, bundled local video skills,
 * clones video-use, installs upstream skills via `npx skills`, and merges MCP servers.
 */

import fs from "node:fs";
import path from "node:path";
import os from "node:os";
import { spawnSync } from "node:child_process";
import { fileURLToPath } from "node:url";

const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);
const REPO_ROOT = path.resolve(__dirname, "..");

const args = process.argv.slice(2);
const hasFlag = (flag) => args.includes(flag);
const getArgValue = (flag) => {
  const idx = args.indexOf(flag);
  return idx !== -1 && idx + 1 < args.length ? args[idx + 1] : null;
};

const SKIP_UPSTREAM = hasFlag("--skip-upstream");
const SKIP_MCP = hasFlag("--skip-mcp");
const SKIP_CLONES = hasFlag("--skip-clones");
const INSTALL_CLI_TOOLS = hasFlag("--install-cli-tools");
const DRY_RUN = hasFlag("--dry-run");
const HOME_DIR = path.resolve(getArgValue("--target-home") || os.homedir());

const GEMINI_DIR = path.join(HOME_DIR, ".gemini");
const GEMINI_RULES_DIR = path.join(GEMINI_DIR, "config", "rules");
const GEMINI_SKILLS_DIR = path.join(GEMINI_DIR, "config", "skills");
const AGENTS_SKILLS_DIR = path.join(HOME_DIR, ".agents", "skills");
const MCP_CONFIG_PATH = path.join(GEMINI_DIR, "antigravity", "mcp_config.json");

function log(msg) {
  console.log(msg);
}

function ensureDir(dirPath) {
  if (!DRY_RUN) {
    fs.mkdirSync(dirPath, { recursive: true });
  }
}

function copyDirRecursive(src, dest) {
  if (DRY_RUN) return;
  try {
    if (fs.lstatSync(dest).isSymbolicLink()) {
      try {
        fs.unlinkSync(dest);
      } catch {
        fs.rmdirSync(dest);
      }
    }
  } catch {}
  fs.cpSync(src, dest, { recursive: true, force: true });
}

function readJson(filePath) {
  return JSON.parse(fs.readFileSync(filePath, "utf8"));
}

function installRule() {
  const src = path.join(REPO_ROOT, "rules", "video-creation-skills.md");
  const dest = path.join(GEMINI_RULES_DIR, "video-creation-skills.md");
  ensureDir(GEMINI_RULES_DIR);
  if (!DRY_RUN) {
    fs.copyFileSync(src, dest);
  }
  log(`[ok] Installed always-on video rule -> ${dest}`);
}

function installLocalSkills(localSkills) {
  for (const skillName of localSkills) {
    const srcDir = path.join(REPO_ROOT, "skills", skillName);
    if (!fs.existsSync(srcDir)) {
      throw new Error(`Missing local skill directory: ${srcDir}`);
    }
    const geminiDest = path.join(GEMINI_SKILLS_DIR, skillName);
    const agentsDest = path.join(AGENTS_SKILLS_DIR, skillName);
    ensureDir(GEMINI_SKILLS_DIR);
    ensureDir(AGENTS_SKILLS_DIR);
    copyDirRecursive(srcDir, geminiDest);
    copyDirRecursive(srcDir, agentsDest);
    log(`[ok] Installed local video skill '${skillName}' -> ${geminiDest} & ${agentsDest}`);
  }
}

function installGitClonedSkills(gitClonedSkills) {
  if (SKIP_CLONES || SKIP_UPSTREAM) {
    log("[skip] Skipping git-cloned skills (video-use)");
    return;
  }
  for (const item of gitClonedSkills) {
    const targetDir = item.defaultDir.replace(/^~/, HOME_DIR);
    ensureDir(path.dirname(targetDir));
    if (!fs.existsSync(targetDir)) {
      log(`[clone] ${item.repository} -> ${targetDir}`);
      if (!DRY_RUN) {
        const res = spawnSync("git", ["clone", item.repository, targetDir], { stdio: "inherit" });
        if (res.status !== 0) {
          console.warn(`[warn] Failed to clone ${item.repository}. Continuing...`);
          continue;
        }
      }
    } else {
      log(`[ok] Found existing ${item.name} -> ${targetDir}`);
    }

    if (!DRY_RUN) {
      for (const baseDir of [GEMINI_SKILLS_DIR, AGENTS_SKILLS_DIR]) {
        ensureDir(baseDir);
        const linkPath = path.join(baseDir, item.name);
        if (!fs.existsSync(linkPath)) {
          try {
            const type = process.platform === "win32" ? "junction" : "dir";
            fs.symlinkSync(targetDir, linkPath, type);
          } catch {
            copyDirRecursive(targetDir, linkPath);
          }
        }
      }
    }
  }
}

function installUpstreamSkills(upstreamPackages) {
  if (SKIP_UPSTREAM) {
    log("[skip] Skipping upstream skill installation (--skip-upstream)");
    return;
  }
  const npxCmd = process.platform === "win32" ? "npx.cmd" : "npx";
  for (const pkg of upstreamPackages) {
    log(`\n[install] ${pkg.category} (${pkg.source}): ${pkg.skills.join(", ")}`);
    const cliArgs = ["--yes", "skills", "add", pkg.source, "--skill", ...pkg.skills, "-g", "-y"];
    if (DRY_RUN) {
      log(`  [dry-run] ${npxCmd} ${cliArgs.join(" ")}`);
      continue;
    }
    const res = spawnSync(npxCmd, cliArgs, {
      stdio: "inherit",
      env: { ...process.env, HOME: HOME_DIR, USERPROFILE: HOME_DIR },
    });
    if (res.status !== 0) {
      console.warn(`[warn] 'skills add ${pkg.source}' exited with status ${res.status}. Continuing...`);
    }
  }
}

function linkAgentsSkillsToGemini(upstreamPackages) {
  if (DRY_RUN) return;
  ensureDir(GEMINI_SKILLS_DIR);
  const allUpstream = upstreamPackages.flatMap((p) => p.skills);
  for (const skillName of allUpstream) {
    const agentSkillPath = path.join(AGENTS_SKILLS_DIR, skillName);
    const geminiSkillPath = path.join(GEMINI_SKILLS_DIR, skillName);
    if (fs.existsSync(agentSkillPath) && !fs.existsSync(geminiSkillPath)) {
      try {
        const type = process.platform === "win32" ? "junction" : "dir";
        fs.symlinkSync(agentSkillPath, geminiSkillPath, type);
      } catch {
        copyDirRecursive(agentSkillPath, geminiSkillPath);
      }
    }
  }
}

function mergeMcpServers() {
  if (SKIP_MCP) {
    log("[skip] Skipping MCP server merge (--skip-mcp)");
    return;
  }
  const template = readJson(path.join(REPO_ROOT, "manifests", "mcp-servers.json"));
  ensureDir(path.dirname(MCP_CONFIG_PATH));

  let current = { mcpServers: {} };
  if (fs.existsSync(MCP_CONFIG_PATH)) {
    try {
      current = readJson(MCP_CONFIG_PATH);
      if (!current.mcpServers || typeof current.mcpServers !== "object") {
        current.mcpServers = {};
      }
      if (!DRY_RUN) {
        fs.copyFileSync(MCP_CONFIG_PATH, `${MCP_CONFIG_PATH}.bak`);
      }
    } catch {
      console.warn(`[warn] Could not parse existing ${MCP_CONFIG_PATH}; skipping MCP merge.`);
      return;
    }
  }

  const added = [];
  for (const [name, cfg] of Object.entries(template.mcpServers || {})) {
    if (!current.mcpServers[name]) {
      current.mcpServers[name] = cfg;
      added.push(name);
    }
  }

  if (!DRY_RUN) {
    fs.writeFileSync(MCP_CONFIG_PATH, JSON.stringify(current, null, 2) + "\n", "utf8");
  }
  log(`[ok] MCP config ready -> ${MCP_CONFIG_PATH} (added: ${added.length ? added.join(", ") : "already present"})`);
}

function installGlobalNpmTools(cliTools) {
  if (!INSTALL_CLI_TOOLS) {
    log("[info] Global CLI tools listed in manifests/cli-tools.json (pass --install-cli-tools to install npm CLIs automatically).");
    return;
  }
  const npmCmd = process.platform === "win32" ? "npm.cmd" : "npm";
  log(`[install] npm install -g ${cliTools.npmGlobal.join(" ")}`);
  if (!DRY_RUN) {
    spawnSync(npmCmd, ["install", "-g", ...cliTools.npmGlobal], { stdio: "inherit" });
  }
}

function printPluginsSummary(pluginsManifest) {
  log("\n=== Recommended Antigravity Video Plugins (Install in Plugins / Marketplace) ===");
  for (const plugin of pluginsManifest.plugins) {
    log(`  - ${plugin.name}: ${plugin.marketplaceId}`);
    log(`    ${plugin.purpose}`);
  }
}

function main() {
  const skillsManifest = readJson(path.join(REPO_ROOT, "manifests", "skills.json"));
  const pluginsManifest = readJson(path.join(REPO_ROOT, "manifests", "plugins.json"));
  const cliTools = readJson(path.join(REPO_ROOT, "manifests", "cli-tools.json"));

  log(`Target home: ${HOME_DIR}${DRY_RUN ? " (DRY RUN)" : ""}`);
  installRule();
  installLocalSkills(skillsManifest.localSkills);
  installGitClonedSkills(skillsManifest.gitClonedSkills);
  installUpstreamSkills(skillsManifest.upstreamPackages);
  linkAgentsSkillsToGemini(skillsManifest.upstreamPackages);
  mergeMcpServers();
  installGlobalNpmTools(cliTools);
  printPluginsSummary(pluginsManifest);
  log("\nDone! Restart or open a new Antigravity chat to use all video editing rules & skills.");
}

main();
