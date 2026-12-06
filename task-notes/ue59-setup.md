# UE 5.9 setup

Status: complete for repository preparation and local verification. Owner: current Codex session; no delegated workers. PR #1 records integration status.
Scope: prepare the clean Bifrost-Walker checkout for UE 5.9; preserve existing Forge membership and Git history. Heavy assets stay ignored. Game features are future work.

| ID | Acceptance | State | Evidence / next action |
| --- | --- | --- | --- |
| A1 | Correct clean source checkout and existing Forge linkage preserved | accepted | Origin davgor/Bifrost-Walker, main initially clean, .forge-world.json points to Bifrost-Walker member. |
| A2 | Native UE 5.9 project with reproducible setup/build | accepted | Setup and Editor build succeeded with MSVC 14.44 and SDK 10.0.26100.0. |
| A3 | Tracked bootstrap map and real editor/plugin checks | accepted | Final editor report ac9eacdc3f2649dab859f5a5e348d27d: 12 passed checks. Live MCP GetCurrentLevel returned Bootstrap; editor exited cleanly. |
| A4 | Heavy/generated assets excluded; small gameplay assets use LFS; source CI configured | accepted | Source policy and syntax passed; 15,481-byte map tracked with LFS. Source CI configured. |
| A5 | Package compiles/cooks and starts successfully | accepted | Package-SeedBoundaryFix succeeded; ten-second DX12 packaged startup loaded Bootstrap and exited 0. |
| A6 | Accurate agent/setup docs and published Git state | accepted | Implementation 0d743624fa10ce1b34b01236fe775e6fc2ae21af pushed and remote hash verified. Both push/PR source-policy CI runs passed. Existing Forge metadata unchanged; fresh remote clone restored the identical LFS map. PR: https://github.com/davgor/Bifrost-Walker/pull/1. |

No tests or CI reruns for green. Diagnose failures and change their cause before checking again.

Observed and removed auto-generated AndroidFileServer token/config before commit. Plugin disabled for this Windows foundation. Original check evidence: Saved/Verification/6e8a9d6627344f67afec2a459dea345e/editor.json.

Package attempt 1 failed (UAT exit 25): six generated ToolsetRegistry manifests imported a module excluded from the Game target. Failed evidence retained in Saved/Logs/Foundation-Package.log. Corrected the cook boundary by excluding the editor-only /ToolsetRegistry content mount in DefaultGame.ini; attempt 2 validates that change.

Package attempt 2 exposed a separate AssetReferenceRestrictions ensure: excluding a whole plugin mount collides with the plugin's referencing domain. Narrowed NeverCook to the specific ToolsetManifestSeed package path; cooker source confirms exact package paths match its directory tree. Attempt 3 checks this correction; previous logs retained.

All local runtime acceptance passed. Owned editor exited without discarding changes. No worker or editor operations remain. See Docs/SetupVerification.md. Source-policy CI runs 47615919347 and 47615937760 passed on the implementation commit; subsequent documentation-only revisions use the same workflow. Final integration and checks are linked from PR #1.
