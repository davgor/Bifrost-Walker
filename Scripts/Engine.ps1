Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'
$script:ProjectRoot = Split-Path $PSScriptRoot -Parent
$script:ProjectFile = Join-Path $script:ProjectRoot 'BifrostWalker.uproject'

function Resolve-BifrostWalkerEngine([string]$EngineRoot) {
    if (-not $EngineRoot) { $EngineRoot = $env:BIFROSTWALKER_UE_ROOT }
    if (-not $EngineRoot) { $EngineRoot = 'C:/Program Files/Epic Games/UE_5.9' }
    $versionPath = Join-Path $EngineRoot 'Engine/Build/Build.version'
    if (-not (Test-Path -LiteralPath $versionPath)) {
        throw "Install UE 5.9 Preview 2 or set BIFROSTWALKER_UE_ROOT. Missing: $versionPath"
    }
    $installed = Get-Content -Raw -LiteralPath $versionPath | ConvertFrom-Json
    $pin = Get-Content -Raw (Join-Path $script:ProjectRoot 'Config/engine-version.json') | ConvertFrom-Json
    foreach ($property in @('MajorVersion', 'MinorVersion', 'PatchVersion', 'Changelist')) {
        if ($installed.$property -ne $pin.$property) {
            throw "Engine pin mismatch for ${property}: expected $($pin.$property), got $($installed.$property). Do not update the pin to bypass verification."
        }
    }
    return (Resolve-Path -LiteralPath $EngineRoot).Path
}

function Invoke-BifrostWalkerTool([string]$Program, [string[]]$Arguments) {
    & $Program @Arguments
    if ($LASTEXITCODE -ne 0) { throw "$Program failed with exit code $LASTEXITCODE" }
}

function Invoke-BifrostWalkerPython([string]$EngineRoot, [string]$ScriptName, [string]$LogName) {
    $editor = Join-Path $EngineRoot 'Engine/Binaries/Win64/UnrealEditor-Cmd.exe'
    $pythonScript = Join-Path $PSScriptRoot $ScriptName
    $log = Join-Path $script:ProjectRoot "Saved/Logs/$LogName"
    Invoke-BifrostWalkerTool $editor @($script:ProjectFile, '-run=pythonscript', "-script=$pythonScript", '-unattended', '-nop4', '-nosplash', '-nullrhi', '-UTF8Output', "-abslog=$log")
}
