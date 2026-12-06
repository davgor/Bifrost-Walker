param([string]$EngineRoot, [ValidateRange(1, 65535)][int]$McpPort = 8000)
. "$PSScriptRoot/Engine.ps1"
$resolvedEngine = Resolve-BifrostWalkerEngine $EngineRoot
Invoke-BifrostWalkerTool (Join-Path $resolvedEngine 'Engine/Binaries/Win64/UnrealEditor.exe') @($script:ProjectFile, '-ModelContextProtocolStartServer', "-ModelContextProtocolPort=$McpPort")
