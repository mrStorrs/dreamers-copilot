[CmdletBinding()]
param(
    [string]$Root = $(if ($PSScriptRoot) { Split-Path $PSScriptRoot -Parent } else { Get-Location }),
    [switch]$SkipInstallSmoke
)

$ErrorActionPreference = "Stop"
$Root = (Resolve-Path $Root).Path
$errors = New-Object System.Collections.Generic.List[string]

function Add-Error {
    param([string]$Message)
    $script:errors.Add($Message)
}

$python = Get-Command python3, python, py -ErrorAction SilentlyContinue | Select-Object -First 1
if (-not $python) { throw "Python 3.11 or newer is required." }
$arguments = @()
if ($python.Name -match '^py(\.exe)?$') { $arguments += '-3' }
$arguments += (Join-Path $Root 'tests/test_copilot.py')
& $python.Source @arguments
if ($LASTEXITCODE -ne 0) { Add-Error "Source validation failed (exit $LASTEXITCODE)." }

if (-not $SkipInstallSmoke) {
    $tmpHome = Join-Path ([System.IO.Path]::GetTempPath()) ("dreamers-copilot-test-" + [guid]::NewGuid().ToString("N"))
    New-Item -ItemType Directory -Path $tmpHome -Force | Out-Null
    try {
        $userInstruction = Join-Path $tmpHome "instructions\user-owned.md"
        $staleCommentRules = Join-Path $tmpHome "instructions\comment-rules.instructions.md"
        $staleGitInstructions = Join-Path $tmpHome "instructions\git.instructions.md"
        $obsoleteManaged = @(
            (Join-Path $tmpHome "skills/dreamers-plan-verify/SKILL.md"),
            (Join-Path $tmpHome "skills/dreamers-simplify/SKILL.md"),
            (Join-Path $tmpHome "skills/dreamers-test/SKILL.md"),
            $staleCommentRules,
            $staleGitInstructions,
            (Join-Path $tmpHome "agents/forge.agent.md"),
            (Join-Path $tmpHome "agents/nova.agent.md"),
            (Join-Path $tmpHome "agents/sage.agent.md"),
            (Join-Path $tmpHome "dreamers/refs/hone-architecture-rubric.md"),
            (Join-Path $tmpHome "dreamers/refs/plan-quality.md"),
            (Join-Path $tmpHome "dreamers/refs/plan-selection.md"),
            (Join-Path $tmpHome "dreamers/templates/plan-guide-selector.md"),
            (Join-Path $tmpHome "dreamers/templates/plan-guide-lite.md"),
            (Join-Path $tmpHome "dreamers/templates/plan-guide-standard.md"),
            (Join-Path $tmpHome "dreamers/templates/plan-guide-complex.md")
        ) + @(Get-Content (Join-Path $Root "scripts/retired-files.txt") | ForEach-Object { Join-Path $tmpHome $_ })
        $userAgent = Join-Path $tmpHome "agents/user-owned.agent.md"
        foreach ($path in (@($userInstruction, $userAgent) + $obsoleteManaged)) {
            New-Item -ItemType Directory -Path (Split-Path $path -Parent) -Force | Out-Null
            Set-Content -Path $path -Value "preserve or remove by ownership" -Encoding utf8NoBOM
        }
        $activeLite = Join-Path $tmpHome "skills/dreamers-lite"
        $legacyFull = Join-Path $tmpHome "skills/dreamers-full"
        $legacyResearch = Join-Path $tmpHome "skills/dreamers-research"
        foreach ($directory in @($activeLite, $legacyFull, $legacyResearch)) {
            New-Item -ItemType Directory -Path $directory -Force | Out-Null
            Set-Content -Path (Join-Path $directory "SKILL.md") -Value "managed" -Encoding utf8NoBOM
            Set-Content -Path (Join-Path $directory "readme.md") -Value "managed" -Encoding utf8NoBOM
        }
        $userSkillFiles = @($activeLite, $legacyResearch) | ForEach-Object { Join-Path $_ "user-owned.md" }
        $userSkillFiles += Join-Path $tmpHome "skills/dreamers-test/readme.md"
        foreach ($path in $userSkillFiles) {
            Set-Content -Path $path -Value "preserve" -Encoding utf8NoBOM
        }

        & (Join-Path $Root "Install-Dreamers.ps1") -CopilotHome $tmpHome -Force | Out-Null

        foreach ($path in @(
            (Join-Path $tmpHome "skills/dreamers/SKILL.md"),
            (Join-Path $tmpHome "skills/dreamers-plan/SKILL.md"),
            (Join-Path $tmpHome "dreamers/refs/plan-format.md"),
            (Join-Path $activeLite "SKILL.md"),
            (Join-Path $tmpHome "instructions\dreamers.comment-rules.instructions.md"),
            (Join-Path $tmpHome "instructions\dreamers.laws.md")
        )) {
            if (-not (Test-Path $path)) { Add-Error "Install smoke missing managed file: $path" }
        }
        foreach ($path in $obsoleteManaged) {
            if (Test-Path $path) { Add-Error "Install smoke retained obsolete managed file: $path" }
        }
        foreach ($path in @($userInstruction, $userAgent)) {
            if ((Get-Content -Raw $path).Trim() -ne "preserve or remove by ownership") {
                Add-Error "Install smoke changed user-owned file: $path"
            }
        }
        foreach ($directory in @($legacyFull, $legacyResearch)) {
            foreach ($managed in @("SKILL.md", "readme.md")) {
                $path = Join-Path $directory $managed
                if (Test-Path $path) { Add-Error "Install smoke retained legacy managed file: $path" }
            }
        }
        foreach ($path in $userSkillFiles) {
            if ((Get-Content -Raw $path).Trim() -ne "preserve") {
                Add-Error "Install smoke changed user-owned skill file: $path"
            }
        }
        if (Test-Path $legacyFull) {
            Add-Error "Install smoke did not prune empty legacy directory: $legacyFull"
        }

        foreach ($directory in @($legacyFull, $legacyResearch)) {
            New-Item -ItemType Directory -Path $directory -Force | Out-Null
            Set-Content -Path (Join-Path $directory "SKILL.md") -Value "managed" -Encoding utf8NoBOM
            Set-Content -Path (Join-Path $directory "readme.md") -Value "managed" -Encoding utf8NoBOM
        }
        foreach ($path in $obsoleteManaged) {
            Set-Content -Path $path -Value "managed" -Encoding utf8NoBOM
        }
        & (Join-Path $Root "Remove-Dreamers.ps1") -CopilotHome $tmpHome | Out-Null

        foreach ($path in @(
            (Join-Path $tmpHome "skills/dreamers/SKILL.md"),
            (Join-Path $tmpHome "skills/dreamers-plan/SKILL.md"),
            (Join-Path $tmpHome "dreamers/refs/plan-format.md"),
            (Join-Path $tmpHome "instructions\dreamers.comment-rules.instructions.md"),
            (Join-Path $tmpHome "instructions\dreamers.laws.md")
        )) {
            if (Test-Path $path) { Add-Error "Remove smoke retained managed file: $path" }
        }
        foreach ($path in $obsoleteManaged) {
            if (Test-Path $path) { Add-Error "Remove smoke retained obsolete managed file: $path" }
        }
        foreach ($path in @($userInstruction, $userAgent)) {
            if ((Get-Content -Raw $path).Trim() -ne "preserve or remove by ownership") {
                Add-Error "Remove smoke changed user-owned file: $path"
            }
        }
        foreach ($directory in @($legacyFull, $legacyResearch)) {
            foreach ($managed in @("SKILL.md", "readme.md")) {
                $path = Join-Path $directory $managed
                if (Test-Path $path) { Add-Error "Remove smoke retained legacy managed file: $path" }
            }
        }
        foreach ($path in $userSkillFiles) {
            if ((Get-Content -Raw $path).Trim() -ne "preserve") {
                Add-Error "Remove smoke changed user-owned skill file: $path"
            }
        }
        if (Test-Path $legacyFull) {
            Add-Error "Remove smoke did not prune empty legacy directory: $legacyFull"
        }

        $userDirectory = Join-Path $tmpHome "skills/dreamers-plan-verify/SKILL.md"
        New-Item -ItemType Directory -Path $userDirectory | Out-Null
        $userFile = Join-Path $userDirectory "user-owned.md"
        Set-Content -LiteralPath $userFile -Value "preserve" -Encoding utf8NoBOM
        foreach ($script in @("Install-Dreamers.ps1", "Remove-Dreamers.ps1")) {
            & (Join-Path $Root $script) -CopilotHome $tmpHome | Out-Null
            if ((Get-Content -Raw -LiteralPath $userFile).Trim() -ne "preserve") {
                Add-Error "$script changed user content in the retired skill directory: $userFile"
            }
        }
    }
    finally {
        if (Test-Path $tmpHome) {
            Remove-Item -LiteralPath $tmpHome -Recurse -Force
        }
    }
}

if ($errors.Count -gt 0) {
    $errors | ForEach-Object { Write-Error $_ }
    exit 1
}

Write-Host "Dreamers Copilot validation passed." -ForegroundColor Green
