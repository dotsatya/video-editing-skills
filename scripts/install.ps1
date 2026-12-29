param(
  [switch]$SkipUpstream,
  [switch]$SkipMcp,
  [switch]$SkipClones,
  [switch]$InstallCliTools,
  [switch]$DryRun,
  [string]$TargetHome = ""
)

$ErrorActionPreference = "Stop"

if (-not (Get-Command node -ErrorAction SilentlyContinue)) {
  Write-Error "Node.js (v18+) is required. Install Node.js from https://nodejs.org/ and re-run."
}

$scriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
$nodeScript = Join-Path $scriptDir "configure-video-skills.mjs"

$nodeArgs = @($nodeScript)
if ($SkipUpstream)    { $nodeArgs += "--skip-upstream" }
if ($SkipMcp)         { $nodeArgs += "--skip-mcp" }
if ($SkipClones)      { $nodeArgs += "--skip-clones" }
if ($InstallCliTools) { $nodeArgs += "--install-cli-tools" }
if ($DryRun)          { $nodeArgs += "--dry-run" }
if ($TargetHome)      { $nodeArgs += @("--target-home", $TargetHome) }

& node @nodeArgs
if ($LASTEXITCODE -ne 0) {
  exit $LASTEXITCODE
}
