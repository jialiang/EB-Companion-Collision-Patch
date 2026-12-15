# Esoteric Ebb Companion Collision Patch

![Preview screenshot](https://github.com/jialiang/EB-Companion-Collision-Patch/blob/master/preview.png?raw=true)

This patch makes collision between the cleric and companions less likely.

## How It Works

The Cleric has a avoidance priority of 50 while Snell and Ettir has 2 and 3 respectively. Lower number means higher priority.
This means that Snell and Ettir ignores you during path-finding, resulting in them walking into you.

This patch sets the cleric's priority to 0. This means:

- Your companions will try to avoid walking into you.
- If you walk into them, they'll try to move out of the way or you'll push them out of the way

Note that if they have nowhere else to go, clipping will still occur.

This patch also increases the radius of the cleric and his companions from 0.25m to 0.3m, giving them more personal space.

## Requirements

Game version 1.0.3. Newer or older game versions might work if the files in `Esoteric Ebb_Data/level[1-24]` is the same.

## Install

1. Make sure `xdelta3.exe`, `apply` folder and `apply.bat` are in the same folder as `Esoteric Ebb.exe`.
2. Run `apply.bat`

## Uninstall

1. Same as Install step 1 but with `undo` folder and `undo.bat`
2. Double-click `undo.bat`.

## Script

Using `patch.py` gives you better control. You would need Python 3.8 or newer installed.

- Run `pip install -r requirements.txt` to install UnityPy.
- Change `GAME_FOLDER` in `patch.py` line 6 to your game installation path if needed.
- Run `python patch.py`.

## Credits

The patching is done by xdelta3 3.3.0 by Joshua MacDonald, included here as `xdelta3.exe`.
It is licensed under the Apache License 2.0: see `xdelta3-LICENSE.txt`.
