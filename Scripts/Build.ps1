param([string]$EngineRoot, [ValidateSet('Editor', 'Game')][string]$Target = 'Editor')
. "$PSScriptRoot/Engine.ps1"
$resolvedEngine = Resolve-BifrostWalkerEngine $EngineRoot
$targetName = if ($Target -eq 'Editor') { 'BifrostWalkerEditor' } else { 'BifrostWalker' }
Invoke-BifrostWalkerTool (Join-Path $resolvedEngine 'Engine/Build/BatchFiles/Build.bat') @($targetName, 'Win64', 'Development', "-Project=$script:ProjectFile", '-WaitMutex', '-NoHotReloadFromIDE')
