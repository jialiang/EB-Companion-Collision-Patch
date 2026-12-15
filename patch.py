import shutil
from pathlib import Path

import UnityPy

GAME_FOLDER = Path(r"C:\Program Files (x86)\Steam\steamapps\common\Esoteric Ebb")
DATA_FOLDER = GAME_FOLDER / "Esoteric Ebb_Data"
BACKUP_FOLDER = GAME_FOLDER / "companion-patch-backup"

RADIUS = 0.3
PRIORITY = 0

PLAYER_SCRIPT_NAME = "PC"
COMPANION_SCRIPT_NAME = "Companion"


def main():
    if not DATA_FOLDER.exists():
        raise SystemExit(f"Game data not found at {DATA_FOLDER}: check GAME_FOLDER")

    # Game might use either character stored in each level or the shared assets one
    level_paths = [
        *DATA_FOLDER.glob("level*"),
        *DATA_FOLDER.glob("sharedassets*.assets"),
    ]

    # Class names stored here
    game_data_path = DATA_FOLDER / "globalgamemanagers.assets"
    environment = UnityPy.load(*(str(path) for path in [*level_paths, game_data_path]))
    changed_files = {}

    for object_reader in environment.objects:
        if object_reader.type.name != "NavMeshAgent":
            continue

        navmesh_object = object_reader.read()
        game_object = navmesh_object.m_GameObject.deref().read()
        component_references = game_object.m_Component
        values = None

        for component_reference in component_references:
            component_reader = component_reference.component.deref()

            if component_reader.type.name != "MonoBehaviour":
                continue

            behavior_object = component_reader.read(check_read=False)
            behavior_script_object = behavior_object.m_Script.deref().read()
            behavior_script_object_classname = behavior_script_object.m_ClassName

            if behavior_script_object_classname == PLAYER_SCRIPT_NAME:
                values = {"m_Radius": RADIUS, "avoidancePriority": PRIORITY}
                break

            if behavior_script_object_classname == COMPANION_SCRIPT_NAME:
                values = {"m_Radius": RADIUS}
                break

        if values is None:
            continue

        tree = object_reader.read_typetree()
        tree.update(values)
        object_reader.save_typetree(tree)
        changed_files[object_reader.assets_file.name] = object_reader.assets_file

    BACKUP_FOLDER.mkdir(parents=True, exist_ok=True)

    for file_name in changed_files:
        backup_path = BACKUP_FOLDER / file_name

        if not backup_path.exists():
            shutil.copy2(DATA_FOLDER / file_name, backup_path)

    for file_name, assets_file in changed_files.items():
        (DATA_FOLDER / file_name).write_bytes(assets_file.save())

    print(f"wrote {len(changed_files)} files, originals are in {BACKUP_FOLDER}")


main()
