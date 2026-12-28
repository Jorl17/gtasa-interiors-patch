# Interiors Patch

Lets you use four large mods together: [Open San Andreas](https://libertycity.net/files/gta-san-andreas/97979-open-san-andreas-interiors-in-the-style.html), [Enterable Hidden Interiors Repatched](https://libertycity.net/files/gta-san-andreas/222241-enterable-hidden-interiors-repatched.html), [RoSA Evolved](https://www.patreon.com/jessica_natalia) and [SA-TrafficEnhanced](https://www.nexusmods.com/gtasanandreas/mods/3115). These mods change some of the same files, so without the patch a part of their changes is lost. Some doors would also still lead to a separate interior, although the same room is now inside the building.

This is one part of [my custom GTA San Andreas mod set](https://github.com/Jorl17/gtasa-mods), the way in which I play the game.

## What you need

- GTA San Andreas **1.0 US** (`gta_sa.exe`). If you have the Steam or the Rockstar version, downgrade it to 1.0 US first.
- [Mod Loader](https://github.com/thelink2012/modloader).
- [Open San Andreas](https://libertycity.net/files/gta-san-andreas/97979-open-san-andreas-interiors-in-the-style.html) 1.0.8.2, the build of 22 December 2026. Keep the unpacked archive, because the script reads it.
- [Enterable Hidden Interiors Repatched](https://libertycity.net/files/gta-san-andreas/222241-enterable-hidden-interiors-repatched.html) 4.0.
- [RoSA Project Evolved](https://www.patreon.com/jessica_natalia), December 2026.
- [SA-TrafficEnhanced](https://www.nexusmods.com/gtasanandreas/mods/3115) 1.0.8.
- [Proper Fixes](https://www.mixmods.com.br/2026/06/sa-proper-fixes/) 2.1.1, the version for [RoSA Evolved](https://www.patreon.com/jessica_natalia). The script reads the file `gta_int.img` in its folder.
- [Python 3](https://www.python.org) with [NumPy](https://github.com/numpy/numpy).

The script finds the mods by the names of their folders in `modloader`: `Enterable Hidden Interiors Repatched`, `RoSA Project Evolved`, `SA-TrafficEnhanced` and `Proper Fixes`.

## Install

The patch is built from the files of your own mods. Those files belong to their authors, so there is no finished patch here.

1. Install everything under "What you need", and download this repository.
2. Run this command in the folder of this repository:

       python -I build.py <unpacked archive of [Open San Andreas](https://libertycity.net/files/gta-san-andreas/97979-open-san-andreas-interiors-in-the-style.html)> <game folder> <new empty folder>

3. Close the game and move the new folder into `modloader`, for example as `modloader/Interiors Patch`.
4. Start the game.

Build the patch again after you update one of the mods. To remove it, delete the folder. None of the other mods is changed.

I normally install my whole game with [App Recipes](https://github.com/Jorl17/app-recipes), my personal installer. You do not need it here.

## How it works

`build.py` writes four things:

- **Doors.** Some doors of [Enterable Hidden Interiors](https://libertycity.net/files/gta-san-andreas/222241-enterable-hidden-interiors-repatched.html) lead into rooms that [Open San Andreas](https://libertycity.net/files/gta-san-andreas/97979-open-san-andreas-interiors-in-the-style.html) has put into their buildings. We write a file `OSAAddon.ini` that moves these doors under the ground. [Open San Andreas](https://libertycity.net/files/gta-san-andreas/97979-open-san-andreas-interiors-in-the-style.html) does the same with the doors of the original game.
- **Collision.** Both interior mods change `int_la_2.col`. We use the version of [Open San Andreas](https://libertycity.net/files/gta-san-andreas/97979-open-san-andreas-interiors-in-the-style.html), because the house of Sweet is replaced there, and that house is the only change of the other mod in this file.
- **Footpaths.** [Open San Andreas](https://libertycity.net/files/gta-san-andreas/97979-open-san-andreas-interiors-in-the-style.html) and [SA-TrafficEnhanced](https://www.nexusmods.com/gtasanandreas/mods/3115) both change `nodes22.dat`. We put the points that [Open San Andreas](https://libertycity.net/files/gta-san-andreas/97979-open-san-andreas-interiors-in-the-style.html) moves into the file of [SA-TrafficEnhanced](https://www.nexusmods.com/gtasanandreas/mods/3115).
- **Textures.** We keep the textures of [RoSA](https://www.patreon.com/jessica_natalia) and add those that [Open San Andreas](https://libertycity.net/files/gta-san-andreas/97979-open-san-andreas-interiors-in-the-style.html) adds or draws again. Small differences come only from compressing the same picture twice, so we ignore them.

`osa_files.py` reads the packed files of [Open San Andreas](https://libertycity.net/files/gta-san-andreas/97979-open-san-andreas-interiors-in-the-style.html), `textures.py` reads texture archives, and `compare.py` compares two pictures.

## Tests

There is no separate test. `build.py` stops when a file is not as we expect, for example after an update of one of the mods, and prints what it wrote.

## Licence

GNU General Public License, version 3, see [LICENSE](LICENSE). GTA San Andreas belongs to Rockstar Games, and the other mods belong to their authors. This project has no connection to them.
