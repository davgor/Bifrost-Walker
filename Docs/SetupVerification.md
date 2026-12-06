# Foundation verification

Verified locally on 2026-12-06 with Unreal Engine 5.9.0 Preview 2, changelist 60738873, Windows x64, MSVC toolchain 14.44.35228 (installation 14.44.35207), Windows SDK 10.0.26100.0.

- Project generation and Development Editor build succeeded.
- `Test.ps1` passed all 12 checks: project/engine identity, seven required plugins, bootstrap map loading, player start and resolved geometry. Final report: `Saved/Verification/ac9eacdc3f2649dab859f5a5e348d27d/editor.json`.
- Development Game build, cook, staging and archive succeeded. Log: `Saved/Logs/Foundation-Package-SeedBoundaryFix.log`.
- Packaged executable initialized DirectX 12, loaded `/Game/BifrostWalker/Maps/Bootstrap`, ran for ten seconds and exited with code 0. Log: `Saved/Logs/Foundation-PackagedStartup.log`. This verifies startup, not visual quality, gameplay acceptance or performance.
- A live editor exposed MCP on loopback, returned its discovery schemas and successfully executed `EditorToolset.LevelToolset.GetCurrentLevel`, returning the bootstrap map. The owned editor then exited through `ExitEditor` without discarding unsaved content. Evidence: `Saved/Verification/mcp-current-level.json` and `Saved/Logs/Foundation-McpEditor.log`.
- The bootstrap map is approximately 15 KiB and stored through Git LFS. A fresh clone from GitHub restored the same SHA-256 (ee22239f89921004f45be20b95d9bcc3c337736185d64f9029fccc43772f8816). Bulk/generated content remains ignored. Source-policy and script syntax checks passed; GitHub Actions supplies the portable checks on published revisions.

The local package is `Artifacts/Windows-20261205-235815/BifrostWalker.exe`. Artifacts, reports and full logs are ignored; they are not available in a fresh clone. Reproduce them with the documented scripts.

## Issues found and fixed

Unreal generated AndroidFileServer settings containing a local token during first startup. The unused AndroidFileServer plugin is now disabled and those settings were removed before committing.

The first package failed because Preview 2 generated runtime tool manifests whose ToolsetRegistry class was excluded from the Game target. Excluding the entire plugin mount then triggered an AssetReferenceRestrictions domain collision. The final correction excludes only `/ToolsetRegistry/ToolsetManifestSeed` from cooking. The corrected package passed. Both failed logs remain locally as `Foundation-Package.log` and `Foundation-Package-CookBoundaryFix.log`; no failed test was rerun unchanged to obtain green.

Epic's Fab plugin reports a ToolsetRegistry dependency declaration warning during project generation/build. Windows builds and packaging pass despite that bundled-plugin warning. Missing non-Windows SDKs are outside this Windows-only foundation. The scripts use Epic's bundled .NET SDK; generated Automation C# projects require Visual Studio 2026, while the native game builds successfully with the installed Visual Studio 2022 tools.

No gameplay features, external asset store, cloud Unreal runner or global agent-host configuration were added by this setup.

Implementation commit `0d743624fa10ce1b34b01236fe775e6fc2ae21af` passed both hosted source-policy runs. [PR #1](https://github.com/davgor/Bifrost-Walker/pull/1) records the final published revision and its checks.
