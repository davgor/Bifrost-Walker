# Dark Mechanicus delivery standards

The Bifrost-Walker member in Forge World holds authoritative tickets, plans, runs and the saved Delivery Standards revision. This document defines the repository's verification contract and the intended long-checkpoint cadence.

## Planned work

Every ticket names specific acceptance cases: initial state, action, expected result and verification method. Plan a sprint around a complete usable deliverable, normally one coherent gameplay loop. Do not split sprints solely to generate checkpoints. Record dependencies, binary asset ownership and the engine version before execution.

## Tickets

Use the granted Dark Mechanicus role and the saved plan. Workers implement bounded tickets; the orchestrator integrates and verifies evidence. Continue through routine decisions without interrupting the person. Do not report a partial feature as complete.

Run the ticket's named tests and affected checks. A flaky failure remains a failure; do not rerun to get green, increase timeouts, add retries or skip checks. Preserve failing logs, diagnose the cause, change the implementation or test, then verify the fix. Editor crashes must be investigated as either project or engine failures with a reproducible case.

Epic tickets are accepted only after review and integration into the epic branch. Standalone Kanban work goes through a PR, passing checks and merge, then Ready for human review. The person determines completion. Record tested, integrated and merged revisions.

## Sprint checkpoint

Before requesting human interaction:

1. Complete and integrate the promised deliverable; resolve blocking findings and outstanding workers.
2. Run `python Scripts/validate_repo.py`, `Scripts/Build.ps1`, `Scripts/Test.ps1`, and `Scripts/Package.ps1` against the integrated revision. Add the named gameplay automation suite as systems are delivered.
3. Launch the packaged build and exercise the acceptance loop. Capture gameplay evidence and relevant performance measurements on the target machine. An editor commandlet or GitHub green check is not packaged runtime acceptance.
4. Review the PR and pass CI, merge according to the saved project policy, verify the remote revision, and identify the exact tested build/commit for the person.
5. Supply a concise checkpoint packet: deliverable, controls, how to launch, tested cases/results, artifact location, known defects, engine build and asset availability. Preserve the failed evidence alongside fixes.

Only the person approves the checkpoint, changes its scope or accepts a material product tradeoff. Stop at that boundary; do not auto-approve or advance.

## Epic closeout

Compare the delivered result with the original outcome and every acceptance criterion. Push and verify the final remote revision, retain useful evidence and restore a clean workspace. Remove only owned temporary worktrees/files after integration is verified. Keep remaining gaps explicit; a handoff or elapsed budget is not completion.

## Current CI boundary

GitHub-hosted CI checks repository policy and PowerShell syntax. It has no licensed Unreal installation. Unreal builds, editor checks and packaging run on the configured Windows machine and must be recorded separately. Do not expose a privileged persistent self-hosted runner to untrusted public pull requests. No cloud build service or asset store is configured by this scaffold.
