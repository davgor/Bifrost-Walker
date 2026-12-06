# Unreal agent tools

The project enables UE 5.9 Preview 2's Model Context Protocol, Toolset Registry, All Toolsets, Python and Editor Scripting Utilities for Editor targets. These are engine plugins; no third-party bridge or cloud account is required for the local server. A host still needs an MCP connection to use it.

Start the pinned editor with `pwsh -File Scripts/OpenEditor.ps1`. The script explicitly starts the server on port 8000. If another editor owns that port, choose an unused port with `-McpPort 8001`. Read the editor log's `Starting MCP server` entry and verify the active project's identity before issuing mutations. Never connect to another project's editor merely because a port responds.

Use the endpoint reported by that launch (normally `http://127.0.0.1:8000/mcp`) as a streamable HTTP MCP connection in the agent host. The engine's Model Context Protocol settings also provide client configuration generation. Generated host connection files are machine-local and ignored. Keep the server on loopback; don't expose it as a public service.

With tool search enabled, `tools/list` exposes discovery/dispatch tools including `list_toolsets`, `describe_toolsets`, `describe_tools` and `call_tool`. Discover each schema before supplying arguments, then invoke the desired editor tool through `call_tool`. Tool names and availability belong to the running engine version, not a hardcoded agent prompt. Use project/world queries to establish identity before editing.

One agent owns the editor session at a time, including map switches, Python execution, PIE and saving. Record and acknowledge handoffs as described in AGENTS.md. Close the editor before native C++ builds that replace its loaded module. Build and commandlet scripts remain usable without a connected MCP host.

For unattended validation, `Scripts/Test.ps1` starts a separate commandlet, checks the project and enabled plugins, loads the tracked map, and writes a fresh report under `Saved/Verification/`. Commandlets do not auto-start MCP unless explicitly requested. A plugin-presence check alone is not proof that the host can invoke tools.

The Game target excludes agent plugins. `DefaultGame.ini` also excludes `/ToolsetRegistry/ToolsetManifestSeed` from cooking: Preview 2 otherwise generates runtime manifests for editor-loaded toolsets, referencing a class intentionally absent from the Game target. Keep this exclusion while the tool registry is Editor-only. The package gate verifies this boundary.
