param([string]$EngineRoot)
. "$PSScriptRoot/Engine.ps1"
$resolvedEngine = Resolve-BifrostWalkerEngine $EngineRoot
$destination = Join-Path $script:ProjectRoot ('Artifacts/Windows-' + (Get-Date -Format 'yyyyMMdd-HHmmss'))
Invoke-BifrostWalkerTool (Join-Path $resolvedEngine 'Engine/Build/BatchFiles/RunUAT.bat') @('BuildCookRun', "-project=$script:ProjectFile", '-noP4', '-platform=Win64', '-clientconfig=Development', '-build', '-cook', '-stage', '-pak', '-iostore', '-package', '-archive', "-archivedirectory=$destination", '-utf8output', '-unattended')
Write-Output "Packaged build: $destination"
