# ATM10 Friends

A small, noncommercial project for one private Minecraft Java server. Our goal is to let friends click Play and rejoin after a pack change without reinstalling the whole game.

## How it works

The Windows launcher uses Prism Launcher and AutoModpack to match the pack selected by the server. Players sign in with their own accounts. First-time trust prompts and game restarts may still be necessary.

The proposed host updater checks [All the Mods 10](https://www.curseforge.com/minecraft/modpacks/all-the-mods-10) once daily. It should match a stable client release to its server files, verify the loader and file hashes, then wait until the server is empty. A verified backup must precede deployment. Failed startup should trigger rollback before players return. This host workflow is still being tested.

## Distribution and privacy

Use original sources and respect each author's distribution settings. Hold an update if a required download is unavailable or permissions are unclear. The public repository includes a read-only metadata example. It contains no mod archives, game files, credentials, private launcher configuration or player data.

## Read-only example

With approved CurseForge API access, set CURSEFORGE_API_KEY privately in the environment and run **python check_release.py** with Python 3.10 or newer. It prints a recent stable Minecraft 1.21.1 release with a server file. It never installs files or changes a server.

[Source code](https://github.com/Muallim718/atm10-friends)

Independent community project. Unaffiliated with All the Mods, CurseForge or Mojang.