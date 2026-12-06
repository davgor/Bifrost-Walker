# BifrostWalker

An anime-styled, third-person action RPG set around a customizable fortress in a dark gothic fantasy void. Start with one player and three NPC companions; co-op comes later.

This repository is the UE project foundation. It contains a native game module, a bootstrap test map, editor automation, asset rules and delivery standards. Combat, companions, missions, crafting, loot, customization and progression are planned, not implemented.

## Development

Use **Unreal Engine 5.9.0 Preview 2**, Windows x64, Visual Studio C++ Build Tools, Windows SDK, PowerShell 7, Python 3 and Git LFS. The exact tested engine build is recorded in `Config/engine-version.json`. Install the engine through Epic Games Launcher; engine files never belong in this repository.

```powershell
git lfs install --local
git lfs pull
pwsh -File Scripts/Setup.ps1
pwsh -File Scripts/Build.ps1
pwsh -File Scripts/Test.ps1
pwsh -File Scripts/Package.ps1
```

Scripts resolve `BIFROSTWALKER_UE_ROOT`, an explicit `-EngineRoot`, or the standard `C:/Program Files/Epic Games/UE_5.9` location. They reject a different engine build. Open `BifrostWalker.uproject` after building, or run `pwsh -File Scripts/OpenEditor.ps1` to select the pinned engine explicitly. The bootstrap map is an engine-primitives sandbox using Unreal's default flying pawn, not an RPG gameplay slice.

`Test.ps1` checks real editor startup, project identity, map loading and required agent plugins through Unreal Python. GitHub Actions validates repository policy and PowerShell syntax only; it does **not** establish an Unreal build or gameplay pass. Engine build, editor checks and packaging evidence are required at delivery checkpoints.

See [agent tools](Docs/AgentTools.md) for the local MCP connection and editor ownership rules.

See [verified setup results](Docs/SetupVerification.md) for the tested toolchain, package and preview-specific cook fix.

## Forge World

Code lives here. Dark Mechanicus tickets, plans and authoritative Delivery Standards live in the `Bifrost-Walker` member of `davgor/Forge-World-davgor`. Follow [AGENTS.md](AGENTS.md) and [delivery standards](Docs/Delivery.md). Do not create ticket databases in code worktrees.

## Assets

Small gameplay Blueprints, data assets and maps use Git LFS. Bulk art/audio/vendor assets and DCC sources are ignored. Do not force-add them. Until external storage is chosen, the reproducible baseline must depend only on tracked content and engine content. See [asset policy](Docs/Assets.md).

See [game direction](Docs/GameDirection.md) for scope and [architecture](Docs/Architecture.md) for implementation boundaries. The public repository does not include third-party game content or grant a license to any such content.
