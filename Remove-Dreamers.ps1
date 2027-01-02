<#
.SYNOPSIS
    Removes Dreamers-installed files from the user's global ~/.copilot directory.

.DESCRIPTION
    Removes only files that the Dreamers install script would have placed.
    Does not touch other agents, skills, or configs in ~/.copilot/.

.PARAMETER CopilotHome
    Override the target Copilot home directory. Defaults to ~/.copilot.

.PARAMETER DryRun
    Show what would be removed without actually deleting anything.

.EXAMPLE
    .\Remove-Dreamers.ps1
    .\Remove-Dreamers.ps1 -DryRun
    .\Remove-Dreamers.ps1 -CopilotHome "D:\custom\.copilot"
#>
[CmdletBinding()]
param(
    [string]$CopilotHome = (Join-Path $HOME ".copilot"),
    [switch]$DryRun
)

$ErrorActionPreference = "Stop"
$RepoRoot = if ($PSScriptRoot) { $PSScriptRoot } else { Get-Location }
$Source = Join-Path $RepoRoot ".github"
$ObsoleteManagedFiles = @(
    "skills/dreamers-plan-verify/SKILL.md",
    "skills/dreamers-simplify/SKILL.md",
    "skills/dreamers-test/SKILL.md",
    "agents/forge.agent.md",
    "agents/nova.agent.md",
    "agents/sage.agent.md",
    "dreamers/refs/hone-architecture-rubric.md",
    "dreamers/refs/plan-quality.md",
    "dreamers/refs/plan-selection.md",
    "dreamers/templates/plan-guide-selector.md",
    "dreamers/templates/plan-guide-lite.md",
    "dreamers/templates/plan-guide-standard.md",
    "dreamers/templates/plan-guide-complex.md",
    "instructions/comment-rules.instructions.md",
    "instructions/git.instructions.md"
) + @(Get-Content (Join-Path $RepoRoot "scripts/retired-files.txt"))

if (-not (Test-Path $Source)) {
    Write-Error "Cannot find .github/ directory at '$Source'. Run this script from the repo root or the repo directory."
    exit 1
}

function Remove-ManagedFiles {
    param(
        [string]$SourceDir,
        [string]$TargetDir,
        [string]$Label
    )
    if (-not (Test-Path $SourceDir)) { return 0 }
    if (-not (Test-Path $TargetDir)) { return 0 }
    $sourceFiles = Get-ChildItem $SourceDir -File
    $count = 0
    foreach ($f in $sourceFiles) {
        $target = Join-Path $TargetDir $f.Name
        if (Test-Path $target) {
            if ($DryRun) {
                Write-Host "  WOULD REMOVE: $target" -ForegroundColor Yellow
            } else {
                Remove-Item $target -Force
                Write-Host "  REMOVED: $($f.Name)" -ForegroundColor Red
            }
            $count++
        }
    }
    # Remove empty directory (only if we manage it and it's now empty)
    if (-not $DryRun -and (Test-Path $TargetDir)) {
        $remaining = Get-ChildItem $TargetDir -Force
        if ($remaining.Count -eq 0) {
            Remove-Item $TargetDir -Force
            Write-Host "  REMOVED empty dir: $TargetDir" -ForegroundColor DarkGray
        }
    }
    return $count
}

function Remove-LegacySkillFiles {
    param([string]$SkillsRoot)
    $count = 0
    foreach ($skillName in @("dreamers-full", "dreamers-research")) {
        $directory = Join-Path $SkillsRoot $skillName
        foreach ($fileName in @("SKILL.md", "readme.md")) {
            $path = Join-Path $directory $fileName
            if (-not (Test-Path $path)) { continue }
            if ($DryRun) {
                Write-Host "  WOULD REMOVE legacy managed file: $path" -ForegroundColor Yellow
            } else {
                Remove-Item -LiteralPath $path -Force
                Write-Host "  REMOVED legacy managed file: $path" -ForegroundColor Red
            }
            $count++
        }
        if (-not $DryRun -and (Test-Path $directory)) {
            $remaining = Get-ChildItem $directory -Force
            if ($remaining.Count -eq 0) {
                Remove-Item -LiteralPath $directory -Force
                Write-Host "  REMOVED empty legacy dir: $directory" -ForegroundColor DarkGray
            }
        }
    }
    return $count
}

function Remove-ObsoleteManagedFiles {
    $count = 0
    foreach ($relativePath in $ObsoleteManagedFiles) {
        $target = Join-Path $CopilotHome ($relativePath -replace '/', [System.IO.Path]::DirectorySeparatorChar)
        if (-not (Test-Path -LiteralPath $target -PathType Leaf)) { continue }
        if ($DryRun) {
            Write-Host "  WOULD REMOVE obsolete managed file: $target" -ForegroundColor Yellow
        } else {
            Remove-Item -LiteralPath $target -Force
            Write-Host "  REMOVED obsolete managed file: $relativePath" -ForegroundColor Red
        }
        $count++
    }
    return $count
}

$verb = if ($DryRun) { "Dreamers Remover (DRY RUN)" } else { "Dreamers Remover" }
Write-Host "`n$verb" -ForegroundColor Cyan
Write-Host "Source:  $Source"
Write-Host "Target:  $CopilotHome`n"

$total = 0

# Agents
Write-Host "[agents]" -ForegroundColor Cyan
$total += Remove-ManagedFiles -SourceDir (Join-Path $Source "agents") -TargetDir (Join-Path $CopilotHome "agents") -Label "agents"

# Skills
Write-Host "[skills]" -ForegroundColor Cyan
$skillSource = Join-Path $Source "skills"
if (Test-Path $skillSource) {
    $skillDirs = Get-ChildItem $skillSource -Directory | Where-Object {
        $_.Name -eq "dreamers" -or $_.Name -like "dreamers-*"
    }
    foreach ($dir in $skillDirs) {
        $targetDir = Join-Path $CopilotHome "skills" $dir.Name
        $total += Remove-ManagedFiles -SourceDir $dir.FullName -TargetDir $targetDir -Label "skills/$($dir.Name)"
    }
    $total += Remove-LegacySkillFiles -SkillsRoot (Join-Path $CopilotHome "skills")
}

# Dreamers refs
Write-Host "[dreamers/refs]" -ForegroundColor Cyan
$total += Remove-ManagedFiles -SourceDir (Join-Path $Source "dreamers" "refs") -TargetDir (Join-Path $CopilotHome "dreamers" "refs") -Label "refs"

# Dreamers templates
Write-Host "[dreamers/templates]" -ForegroundColor Cyan
$total += Remove-ManagedFiles -SourceDir (Join-Path $Source "dreamers" "templates") -TargetDir (Join-Path $CopilotHome "dreamers" "templates") -Label "templates"

# Clean up empty dreamers directory
if (-not $DryRun -and (Test-Path (Join-Path $CopilotHome "dreamers"))) {
    $remaining = Get-ChildItem (Join-Path $CopilotHome "dreamers") -Force -Recurse
    if ($remaining.Count -eq 0) {
        Remove-Item (Join-Path $CopilotHome "dreamers") -Force -Recurse
        Write-Host "  REMOVED empty dir: dreamers/" -ForegroundColor DarkGray
    }
}

# Instructions
Write-Host "[instructions]" -ForegroundColor Cyan
$total += Remove-ObsoleteManagedFiles
$total += Remove-ManagedFiles -SourceDir (Join-Path $Source "instructions") -TargetDir (Join-Path $CopilotHome "instructions") -Label "instructions"

$action = if ($DryRun) { "Would remove" } else { "Removed" }
Write-Host "`n$action $total file(s).`n" -ForegroundColor Cyan
