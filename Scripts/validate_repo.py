"""Validate project descriptors, asset boundaries and staged Git objects without UE."""
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MAX_BYTES = 20 * 1024 * 1024


def git(*args, input=None):
    return subprocess.run(["git", "-C", str(ROOT), *args], input=input,
                          stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=True).stdout


def validate():
    project = json.loads((ROOT / "BifrostWalker.uproject").read_text(encoding="utf-8"))
    pin = json.loads((ROOT / "Config/engine-version.json").read_text(encoding="utf-8"))
    assert project["EngineAssociation"] == "5.9", "Project engine association must be 5.9"
    assert (pin["MajorVersion"], pin["MinorVersion"]) == (5, 9), "Unexpected engine pin"
    assert isinstance(pin["Changelist"], int) and pin["Changelist"] > 0, "Exact engine changelist required"
    assert project["Modules"] == [{"Name": "BifrostWalker", "Type": "Runtime", "LoadingPhase": "Default"}]
    plugins = {item["Name"]: item for item in project["Plugins"]}
    for name in ("PythonScriptPlugin", "EditorScriptingUtilities", "ModelContextProtocol", "ToolsetRegistry", "AllToolsets"):
        assert plugins[name]["Enabled"] and plugins[name]["TargetAllowList"] == ["Editor"], f"Editor-only plugin missing: {name}"

    ignored = ["Content/Art/mesh.uasset", "Content/Audio/music.uasset", "SourceArt/model.blend",
               "Plugins/Vendor/Pack/Content/mesh.uasset", "Plugins/Test/Intermediate/file.obj",
               "Saved/Logs/run.log", "Artifacts/Windows/BifrostWalker.exe", ".env"]
    for path in ignored:
        assert git("check-ignore", "--no-index", path).strip(), f"Bulk/generated path is not ignored: {path}"
    for path in ("Source/BifrostWalker/BifrostWalker.cpp", "Content/BifrostWalker/Maps/Bootstrap.umap", "Content/BifrostWalker/Data/Party.uasset"):
        proc = subprocess.run(["git", "-C", str(ROOT), "check-ignore", "--no-index", path], capture_output=True)
        assert proc.returncode == 1, f"Required source/gameplay path is ignored: {path}"

    files = git("ls-files", "-z").decode().split("\0")
    for name in filter(None, files):
        # Read staged objects so LFS payloads and local generated files cannot hide a bad commit.
        data = git("show", ":" + name)
        assert len(data) <= MAX_BYTES, f"Oversized Git object: {name}"
        is_asset = name.lower().endswith((".uasset", ".umap"))
        if is_asset:
            pointer = data.decode("ascii")
            assert pointer.startswith("version https://git-lfs.github.com/spec/v1\n"), f"Asset must use LFS: {name}"
            size = re.search(r"^size (\d+)$", pointer, re.MULTILINE)
            assert size and int(size.group(1)) <= MAX_BYTES, f"Bulk asset must stay outside Git: {name}"
        proc = subprocess.run(["git", "-C", str(ROOT), "check-ignore", "--no-index", name], capture_output=True)
        assert proc.returncode == 1, f"Ignored file was force-added: {name}"
    print(f"Repository policy passed ({len(list(filter(None, files)))} tracked files; UE build not checked).")


if __name__ == "__main__":
    try:
        validate()
    except (AssertionError, KeyError, ValueError, subprocess.CalledProcessError) as error:
        print(f"Repository validation failed: {error}", file=sys.stderr)
        sys.exit(1)
