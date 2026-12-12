# Simple script to move Source Engine mods to the Sourcemods folder
# Drag in drag works, or having the script in a folder where the mod/mods is/are located

import os
import shutil
import winreg
import sys

dir_path = os.path.dirname(os.path.realpath(sys.argv[0]))

if len(sys.argv) > 1:
    search_paths = sys.argv[1:]
else:
    search_paths = [dir_path]

Gameinfo_File = 'gameinfo.txt'

# Finds the sourcemods folder

def find_sourcemods():
    try:
        key = winreg.OpenKey(
            winreg.HKEY_CURRENT_USER,
            r"Software\Valve\Steam"
        )

        steam_path, _ = winreg.QueryValueEx(key, "SteamPath")
        winreg.CloseKey(key)

        sourcemods_path = os.path.join(
            steam_path, "steamapps", "sourcemods"
        )

        return sourcemods_path

    except FileNotFoundError:
        print("Steam installation was not found!")
        return None

    
SourceModsFolder = find_sourcemods()

# Serches for a gameinfo.txt and gets the path of the folder it's in + Moves it to Sourcemods folder

def find_gameinfo_and_move_folder():
    if not SourceModsFolder:
        return
    
    found = False

    for path in search_paths:
        for root, dirs, files in os.walk(path):
            for file in files:
                if file == Gameinfo_File:
                    mod_path = os.path.dirname(os.path.join(root, file))

                    print("Path of the mod:", mod_path)
                    shutil.move(mod_path, SourceModsFolder)
                    found = True

    if not found:
        print("No path with gameinfo.txt was found!")
        print("Source Engine mods are requried to have one.")


def main():
    find_gameinfo_and_move_folder()

main()