"""Integration checks against the actual editor and tracked baseline content."""
import json
import os
from pathlib import Path

import unreal

root = Path(unreal.Paths.convert_relative_path_to_full(unreal.Paths.project_dir()))
report = Path(os.environ["BIFROSTWALKER_EDITOR_REPORT"])
checks = []


def require(condition, label):
    if not condition:
        raise RuntimeError(label)
    checks.append(label)


try:
    require(Path(unreal.Paths.get_project_file_path()).stem == "BifrostWalker", "Running project is BifrostWalker")
    require(unreal.SystemLibrary.get_engine_version().startswith("5.9."), "Running engine is UE 5.9")
    enabled = set(unreal.PluginBlueprintLibrary.get_enabled_plugin_names())
    for name in ("AllToolsets", "ModelContextProtocol", "ToolsetRegistry", "PythonScriptPlugin", "EditorScriptingUtilities", "EnhancedInput", "GameplayAbilities"):
        require(name in enabled, f"Plugin enabled: {name}")
    level = unreal.get_editor_subsystem(unreal.LevelEditorSubsystem)
    require(level.load_level("/Game/BifrostWalker/Maps/Bootstrap"), "Tracked bootstrap map loads")
    actors = unreal.get_editor_subsystem(unreal.EditorActorSubsystem).get_all_level_actors()
    require(any(isinstance(actor, unreal.PlayerStart) for actor in actors), "Bootstrap has a player start")
    require(any(isinstance(actor, unreal.StaticMeshActor) and actor.static_mesh_component.static_mesh for actor in actors), "Bootstrap geometry resolves")
    result = {"status": "passed", "engine": unreal.SystemLibrary.get_engine_version(), "checks": checks}
except Exception as error:
    result = {"status": "failed", "checks": checks, "error": str(error)}
    raise
finally:
    report.parent.mkdir(parents=True, exist_ok=True)
    report.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
