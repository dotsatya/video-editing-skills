<#
.SYNOPSIS
  Syncs your local Antigravity video creation rule and bundled local video skills
  into this repository before committing and pushing updates to GitHub.
#>
$ErrorActionPreference = "Stop"

$repoRoot = Split-Path -Parent (Split-Path -Parent $MyInvocation.MyCommand.Path)
$geminiRoot = Join-Path $HOME ".gemini"

$ruleSrc = Join-Path $geminiRoot "config\rules\video-creation-skills.md"
$ruleDst = Join-Path $repoRoot "rules\video-creation-skills.md"
if (Test-Path $ruleSrc) {
  $content = Get-Content -LiteralPath $ruleSrc -Raw
  $content = $content -replace [regex]::Escape("C:\Users\Asus\Developer\video-use\helpers\"), "~/Developer/video-use/helpers/"
  $content = $content -replace [regex]::Escape("C:\Users\Asus\.gemini\antigravity\mcp_config.json"), "~/.gemini/antigravity/mcp_config.json"
  Set-Content -LiteralPath $ruleDst -Value $content -NoNewline -Encoding UTF8
  Write-Host "[synced] $ruleSrc -> $ruleDst (portable paths)"
}

foreach ($skill in @("video-editing","microblogs","shorts-review-kit","edit","script-and-audio","motion-frames-explainer","rea-video","shot-director","still-to-film")) {
  $srcDir = Join-Path $geminiRoot "config\skills\$skill"
  $dstDir = Join-Path $repoRoot "skills\$skill"
  if (Test-Path $srcDir) {
    if (Test-Path $dstDir) { Remove-Item -Recurse -Force $dstDir }
    Copy-Item -LiteralPath $srcDir -Destination $dstDir -Recurse -Force
    Write-Host "[synced] $skill"
  } else {
    Write-Warning "Missing skill folder: $srcDir"
  }
}

Write-Host "`nNext steps to publish your updates:"
Write-Host "  git status"
Write-Host "  git add . && git commit -m `"Update video editing rules and skills`" && git push"
