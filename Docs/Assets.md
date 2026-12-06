# Asset policy

Track source, configuration, scripts, documentation and small gameplay assets. `.uasset` and `.umap` files use Git LFS and are lockable; use a single writer for each binary asset. Git cannot merge these assets safely as text.

Ignored bulk locations:

| Location | Purpose |
| --- | --- |
| `SourceArt/` | Blender, layered textures, raw animations and source exports |
| `ExternalAssets/` | Local downloaded packs and staging |
| `Content/Art/` | Heavy imported meshes, textures, materials and animations |
| `Content/Audio/`, `Content/Movies/` | Audio and video libraries |
| `Content/External/` | External content packs |
| `Plugins/Marketplace/`, `Plugins/Vendor/` | Third-party binary/content plugins |
| `Artifacts/` | Packaged builds and captures |

Place versioned gameplay content under `Content/BifrostWalker/` (Maps, Blueprints, Data, UI). Do not reference ignored content from the shared baseline until it has an agreed, reproducible restoration process. `.gitignore` cannot apply file-size rules: repository validation rejects staged files or LFS payload declarations above 20 MiB. Move large content to an excluded location instead of bypassing the check.

External storage has deliberately not been configured. Ignored files are local-only and are not a backup. Before a future asset delivery, record source URL or author, license, content hash, version, destination and restoration steps in a tracked manifest. Do not commit paid vendor content to this public repository.

For a fresh checkout, run `git lfs pull`; the bootstrap map must be available without external packs. LFS availability is part of checkout validation, not an excuse to treat missing content as optional.
