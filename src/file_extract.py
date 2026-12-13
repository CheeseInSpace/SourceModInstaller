
import os
import sys
import shutil
import tempfile
import subprocess
import zipfile
import rarfile
import py7zr

from pathlib import Path

# Configuration
if getattr(sys, 'frozen', False):
    SCRIPT_DIR = Path(sys.executable).resolve().parent
else:
    SCRIPT_DIR = Path(__file__).resolve().parent

INSTALLER_EXE = SCRIPT_DIR / "SourceMod Installer.exe"

SUPPORTED_FORMATS = (".zip", ".7z", ".rar")


def extract_archive(archive, destination):
    extension = archive.suffix.lower()

    print(f"Extracting: {archive.name}")

    if extension == ".zip":
        with zipfile.ZipFile(archive, "r") as z:
            z.extractall(destination)

    elif extension == ".7z":
        with py7zr.SevenZipFile(archive, mode="r") as z:
            z.extractall(path=destination)

    elif extension == ".rar":
        with rarfile.RarFile(archive) as r:
            r.extractall(destination)

    else:
        raise ValueError("Unsupported archive format!")

    print("Extraction completed!")


def run_installer(folder):
    if INSTALLER_EXE.exists():
        command = [str(INSTALLER_EXE), str(folder)]

    else:
        print("Could not find SourceMod Installer!")
        return

    print("Starting SourceMod Installer...")

    subprocess.run(command, cwd=SCRIPT_DIR)


def main():
    if len(sys.argv) > 1:
        archive = Path(sys.argv[1].strip('"'))
    else:
        archive = Path(input("Drag an archive here: ").strip('"'))

    if not archive.is_file():
        print("Archive not found!")
        input("Press Enter to exit...")
        return

    if archive.suffix.lower() not in SUPPORTED_FORMATS:
        print("Unsupported archive format!")
        input("Press Enter to exit...")
        return

    try:
        with tempfile.TemporaryDirectory(prefix="SourceMod_") as temp:
            extract_path = Path(temp)

            extract_archive(archive, extract_path)

            run_installer(extract_path)

    except Exception as e:
        print(f"Error: {e}")

    input("Press Enter to exit...")

main()    