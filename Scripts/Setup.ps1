param([string]$EngineRoot)
. "$PSScriptRoot/Engine.ps1"
$resolvedEngine = Resolve-BifrostWalkerEngine $EngineRoot
Push-Location $script:ProjectRoot
try {
    Invoke-BifrostWalkerTool git @('lfs', 'install', '--local')
    Invoke-BifrostWalkerTool git @('lfs', 'pull')
    Invoke-BifrostWalkerTool python @('Scripts/validate_repo.py')
    Invoke-BifrostWalkerTool (Join-Path $resolvedEngine 'Engine/Build/BatchFiles/Build.bat') @('-projectfiles', "-project=$script:ProjectFile", '-game', '-engine')
} finally { Pop-Location }
