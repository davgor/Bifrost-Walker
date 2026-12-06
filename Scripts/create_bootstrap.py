"""One-time creation of the tracked bootstrap map, run inside Unreal Editor."""
import unreal

MAP = "/Game/BifrostWalker/Maps/Bootstrap"
if unreal.EditorAssetLibrary.does_asset_exist(MAP):
    raise RuntimeError(f"Refusing to overwrite existing map: {MAP}")

level = unreal.get_editor_subsystem(unreal.LevelEditorSubsystem)
if not level.new_level(MAP):
    raise RuntimeError("Could not create bootstrap map")

actors = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
floor = actors.spawn_actor_from_class(unreal.StaticMeshActor, unreal.Vector(0, 0, -50))
floor.set_actor_label("BootstrapFloor")
floor.static_mesh_component.set_static_mesh(unreal.load_asset("/Engine/BasicShapes/Cube"))
floor.set_actor_scale3d(unreal.Vector(20, 20, 1))
start = actors.spawn_actor_from_class(unreal.PlayerStart, unreal.Vector(0, 0, 150))
start.set_actor_label("BootstrapPlayerStart")
light = actors.spawn_actor_from_class(unreal.DirectionalLight, unreal.Vector(0, 0, 500), unreal.Rotator(-45, 30, 0))
light.set_actor_label("BootstrapSun")
actors.spawn_actor_from_class(unreal.SkyLight, unreal.Vector(0, 0, 400))
if not level.save_current_level():
    raise RuntimeError("Could not save bootstrap map")
unreal.log("BIFROSTWALKER_BOOTSTRAP_CREATED")
