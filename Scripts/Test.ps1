param([string]$EngineRoot)
. "$PSScriptRoot/Engine.ps1"
$resolvedEngine = Resolve-BifrostWalkerEngine $EngineRoot
Push-Location $script:ProjectRoot
try {
    Invoke-BifrostWalkerTool python @('Scripts/validate_repo.py')
    # Each run gets a new report path. Stale evidence cannot satisfy this invocation.
    $runId = [guid]::NewGuid().ToString('N')
    $report = Join-Path $script:ProjectRoot "Saved/Verification/$runId/editor.json"
    $env:BIFROSTWALKER_EDITOR_REPORT = $report
    Invoke-BifrostWalkerPython $resolvedEngine 'verify_editor.py' "BifrostWalker-Verify-$runId.log"
    if (-not (Test-Path -LiteralPath $report)) { throw "Editor did not produce its verification report: $report" }
    $result = Get-Content -Raw -LiteralPath $report | ConvertFrom-Json
    if ($result.status -ne 'passed' -or $result.checks.Count -lt 4) { throw "Editor verification failed: $report" }
    Write-Output "Editor verification passed: $report"
} finally {
    Remove-Item Env:BIFROSTWALKER_EDITOR_REPORT -ErrorAction SilentlyContinue
    Pop-Location
}
