[CmdletBinding()]
param()

Set-StrictMode -Version Latest
$ErrorActionPreference = "Stop"

$repoRoot = Split-Path -Parent $PSScriptRoot
Set-Location -LiteralPath $repoRoot

$venvPython = Join-Path $repoRoot ".venv\Scripts\python.exe"
if (Test-Path -LiteralPath $venvPython) {
    $pythonExe = $venvPython
} else {
    $pythonExe = (Get-Command python -ErrorAction Stop).Source
}

$env:PYTHONUTF8 = "1"
$env:PYTHONIOENCODING = "utf-8"

function Invoke-Step {
    param(
        [Parameter(Mandatory)]
        [string]$Label,
        [Parameter(Mandatory)]
        [string]$Exe,
        [Parameter(Mandatory)]
        [string[]]$Arguments
    )

    Write-Host "==> $Label"
    & $Exe @Arguments
    if ($LASTEXITCODE -ne 0) {
        throw "$Label failed with exit code $LASTEXITCODE"
    }
}

Invoke-Step -Label "Compile maintained Python" -Exe $pythonExe -Arguments @(
    "-m", "compileall", "-q", "tests", "tools"
)
Invoke-Step -Label "Ruff (E9 + F)" -Exe $pythonExe -Arguments @(
    "-m", "ruff", "check", "--select", "E9,F", "--target-version", "py311",
    "tests", "tools"
)
Invoke-Step -Label "Pytest" -Exe $pythonExe -Arguments @(
    "-m", "pytest", "tests", "-q"
)
Invoke-Step -Label "Validate root SKILL.md and assets" -Exe $pythonExe -Arguments @(
    "tools\validate_skills.py"
)
Invoke-Step -Label "Check fork divergence registry" -Exe $pythonExe -Arguments @(
    "tools\check_divergence.py"
)

$nodeExe = (Get-Command node -ErrorAction Stop).Source
$mjsFiles = @(& git ls-files "*.mjs")
if ($LASTEXITCODE -ne 0) {
    throw "git ls-files failed with exit code $LASTEXITCODE"
}
if ($mjsFiles.Count -eq 0) {
    throw "No tracked .mjs files found"
}
Write-Host "==> Node syntax check ($($mjsFiles.Count) .mjs files)"
foreach ($file in $mjsFiles) {
    & $nodeExe --check $file
    if ($LASTEXITCODE -ne 0) {
        throw "node --check failed for $file with exit code $LASTEXITCODE"
    }
}

Invoke-Step -Label "Product selftest (CS-1 and cue checks)" -Exe $nodeExe -Arguments @(
    "scripts/selftest.mjs"
)
Invoke-Step -Label "Check maintenance Markdown links" -Exe $pythonExe -Arguments @(
    "tools\check_links.py"
)

Write-Host "WINDOWS DEV CHECK GREEN"
