$ErrorActionPreference = 'Stop'
$Root = Split-Path -Parent $PSScriptRoot
Push-Location $Root
try {
    if (Get-Command py -ErrorAction SilentlyContinue) {
        & py -3 maintenance/maintain.py
    } else {
        & python maintenance/maintain.py
    }
    $Code = $LASTEXITCODE
} finally {
    Pop-Location
}
exit $Code
