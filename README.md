# Interiors Patch

Lets [Open San Andreas](https://libertycity.net/files/gta-san-andreas/97979-open-san-andreas-interiors-in-the-style.html), [Enterable Hidden Interiors Repatched](https://libertycity.net/files/gta-san-andreas/222241-enterable-hidden-interiors-repatched.html), [RoSA Evolved](https://www.patreon.com/jessica_natalia) and [SA-TrafficEnhanced](https://www.nexusmods.com/gtasanandreas/mods/3115) work together.

A script that builds a mod folder for GTA San Andreas. It is part of [my custom GTA San Andreas mod set](https://github.com/Jorl17/gtasa-mods), the way in which I play the game. That repository lists all the parts.

## What you need

- GTA San Andreas **1.0 US** (`gta_sa.exe`). Other versions have other addresses, and Steam and Rockstar copies must be downgraded first.
- [Mod Loader](https://github.com/thelink2012/modloader) and an [ASI loader](https://github.com/ThirteenAG/Ultimate-ASI-Loader).
- [Open San Andreas (OSA)](https://libertycity.net/files/gta-san-andreas/97979-open-san-andreas-interiors-in-the-style.html) 1.0.8.2, the build of 22 December 2026.
- [Enterable Hidden Interiors Repatched](https://libertycity.net/files/gta-san-andreas/222241-enterable-hidden-interiors-repatched.html) 4.0.
- [RoSA Project Evolved](https://www.patreon.com/jessica_natalia), December 2026.
- [SA-TrafficEnhanced](https://www.nexusmods.com/gtasanandreas/mods/3115) 1.0.8.
- Python 3 with Pillow.

## Install

1. Install everything under "What you need".
2. Run `build.py` as described under "Build". It writes a mod folder.
3. Put that folder into `modloader`.
4. Start the game. To remove it, delete the folder again.

I install my own setup with [App Recipes](https://github.com/Jorl17/app-recipes), my personal tool that puts a whole modded game together from a recipe. You do not need it for this add-on.

## How it works

Build the App Recipes Interiors Patch, a Mod Loader folder that lets Open
San Andreas (OSA), Enterable Hidden Interiors Repatched (EHI), RoSA Evolved
and SA-TrafficEnhanced work together. None of those mods is changed.

    python -I build.py <unpacked OSA archive> <game folder> <output folder>

Run it again after updating any of these mods.

## Build

See the comment at the top of `build.py`.

## Licence

GNU General Public License, version 3, see [LICENSE](LICENSE). GTA San Andreas belongs to Rockstar Games, and the other mods to their authors. This project has no connection to them.
