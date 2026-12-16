# Esoteric Ebb Companion Collision Patch

![Preview screenshot](https://github.com/jialiang/EB-Companion-Collision-Patch/blob/master/preview.png)

This patch makes collision between the cleric and companions less likely.

3 install methods are provided: xdelta, Python or BepInEx. The first two modify game files directly while BepInEx does not. Use only one of the methods, do not mix.

## How It Works

In the game, the cleric has an avoidance priority of 50 while Snell and Ettir have 2 and 3 respectively. Lower number means higher priority.
This means that Snell and Ettir ignore you during path-finding, resulting in them walking into you.

This patch sets the cleric's priority to 0. This means:

- Your companions will try to avoid walking into you.
- If you walk into them, they'll try to move out of the way or you'll push them out of the way.

Note that if they have nowhere else to go, clipping will still occur.

This patch also increases the radius of the cleric and his companions from 0.25m to 0.3m, giving them more personal space.

## xdelta

### Requirements

- Game version 1.0.3. Newer or older game versions might still work if the files `level1` to `level24` and `sharedassets1.assets` in the folder `Esoteric Ebb_Data` are the same.

### Install

1. Make sure `xdelta3.exe`, `apply` folder and `apply.bat` inside `xdelta` folder are in the same folder as `Esoteric Ebb.exe`.
2. Run `apply.bat`.

### Uninstall

1. Same as Install step 1 but with `undo` folder and `undo.bat`.
2. Run `undo.bat`.

## Python

### Requirements

- Python 3.8 or newer

### Install

1. Run `pip install -r requirements.txt` in the `python` folder to install UnityPy.
2. Change `GAME_FOLDER` in `patch.py` line 6 to your game installation path if needed.
3. Run `python patch.py`.

### Uninstall

1. Copy and replace with the backups in the folder `companion-patch-backup`. These were automatically created during installation.

## BepInEx

### Requirements

- [BepInEx Bleeding Edge (BE) builds](https://builds.bepinex.dev/projects/bepinex_be), BepInEx-Unity.IL2CPP-win-x64 738 and above.
- Internet connection because BepInEx downloads Unity libraries to set itself up on first launch.

### Install

1. Extract the BepInEx zip into the same folder as `Esoteric Ebb.exe`.
2. Copy `EsotericEbb.CompanionCollision.dll` into `BepInEx/plugins` (Get it from [Releases](https://github.com/jialiang/EB-Companion-Collision-Patch/releases)).

### Uninstall

1. Delete `EsotericEbb.CompanionCollision.dll` from `BepInEx/plugins`.
2. To remove BepInEx, delete the folders `BepInEx` and `dotnet` and the files `winhttp.dll`, `doorstop_config.ini`, `.doorstop_version` and `changelog.txt`.

### Build

0. Install .NET SDK 6.0 or above and run the game with BepInEx at least once.
1. Change `GameFolder` in `CompanionCollision.csproj` line 16 to your game installation path if needed.
2. Run `dotnet build -c Release` in the `bepInEx` folder.
3. Find `EsotericEbb.CompanionCollision.dll` in `bin/Release/net6.0`.

### Aside

We need BepInEx Build 738 because it's the first to use Il2CppInterop 1.5.

For context, Unity strips away unused functions, in this case setters and getters for radius and avoidance priority. Given this, if we want to use these functions, BepInEx would need to reconstruct them from the Unity libraries. Also to note, in Unity 6, the aforementioned setters and getters call generic methods (functions with placeholder type T).

Il2CppInterop 1.5 is the earliest version that can reconstruct stripped functions whose code uses generic methods.

## Credits

The xdelta patching is done by xdelta3 3.3.0 by Joshua MacDonald, included here as `xdelta3.exe`.
It is licensed under the Apache License 2.0: see `xdelta3-LICENSE.txt`.
