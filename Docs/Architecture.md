# Architecture direction

## Current foundation

One runtime module (`BifrostWalker`) and separate Game/Editor build targets. The bootstrap map uses engine primitives and the engine's default game mode. Enhanced Input and Gameplay Abilities are enabled for future work; no game systems depend on them yet. Python and All Toolsets are editor-only project plugins.

## Planned boundaries

- **Combat and movement:** C++ gameplay components with Enhanced Input. Evaluate Gameplay Ability System in the first combat slice; keep animation/presentation separate from authoritative combat state.
- **Party and roster:** stable character identifiers and separate player/AI control ownership. Initial roster deployment is one player and three NPCs. Avoid persisting pointers to spawned actors.
- **Missions:** deterministic seeded room graphs and encounter data. Keep topology generation independent of world spawning so connectivity, reachability and repeatability can be tested without rendering.
- **Weapons and loot:** immutable part definitions plus generated item instances containing seed, rolled affixes and version. Validate part compatibility and roll bounds in C++.
- **Appearance:** cosmetic identifiers, dye channels and transmog references separate from item stats. Use soft references for optional presentation content.
- **Fortress and saves:** stable placement identifiers, versioned save schemas and migration tests. Persist logical state, not runtime actor addresses.
- **Future networking:** keep authority and ownership explicit; do not imply a replicated implementation exists. Add network acceptance tests when co-op enters scope.

Keep related code together until build times, ownership or dependency boundaries justify another module or plugin. New systems need behavior tests, not empty interfaces or unused scaffolding.

## Automation

The supported command entry points are `Scripts/*.ps1`. All Toolsets must be enabled explicitly because UE 5.9 Preview 2 can start MCP without usable editing tools. Discover the running editor's actual tools and endpoint; never guess a port or treat a listening server as proof that tools work. Keep MCP local and project-scoped. Agent connection credentials and local host settings are never committed.
