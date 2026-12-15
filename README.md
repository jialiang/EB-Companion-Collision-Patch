# Esoteric Ebb Companion Collision Patch

![Preview screenshot](https://github.com/jialiang/EB-Companion-Collision-Patch/blob/master/preview.png)

This patch makes collision between the cleric and companions less likely.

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

## Credits

The patching is done by xdelta3 3.3.0 by Joshua MacDonald, included here as `xdelta3.exe`.
It is licensed under the Apache License 2.0: see `xdelta3-LICENSE.txt`.
