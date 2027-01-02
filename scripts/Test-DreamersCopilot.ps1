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
        $userFiles = @("instructions/user-owned.md", "agents/user-owned.agent.md", "skills/dreamers-lite/user-owned.md") |
            ForEach-Object { Join-Path $tmpHome $_ }
        foreach ($path in $userFiles) {
            New-Item -ItemType Directory -Path (Split-Path $path -Parent) -Force | Out-Null
            Set-Content -Path $path -Value "preserve" -Encoding utf8NoBOM
        }
        $managedFiles = @(
            "skills/dreamers/SKILL.md", "skills/dreamers-lite/SKILL.md", "skills/dreamers-lite/readme.md", "agents/vigil.agent.md",
            "dreamers/refs/plan-format.md", "dreamers/templates/pr-description.md", "instructions/dreamers.instructions.md"
        ) | ForEach-Object { Join-Path $tmpHome $_ }

        & (Join-Path $Root "Install-Dreamers.ps1") -CopilotHome $tmpHome -Force | Out-Null
        foreach ($path in $managedFiles) {
            if (-not (Test-Path $path)) { Add-Error "Install did not create: $path" }
        }

        & (Join-Path $Root "Remove-Dreamers.ps1") -CopilotHome $tmpHome | Out-Null
        foreach ($path in $managedFiles) {
            if (Test-Path $path) { Add-Error "Remove left behind: $path" }
        }

        foreach ($path in $userFiles) {
            if (-not (Test-Path $path) -or (Get-Content -Raw $path).Trim() -ne "preserve") {
                Add-Error "User file changed: $path"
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
