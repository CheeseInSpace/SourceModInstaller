from pathlib import Path
import sys

APP_EXE_NAME = "SourceMod Installer.exe"
ARCHIVE_EXE_NAME = "File Extractor.exe"

MENU_NAME = "Install Source Mod from Folder"
ARCHIVE_MENU_NAME = "Install Source Mod from Archive"

REGISTRY_KEY = r"Software\Classes\Directory\shell\InstallSourceMod"
ARCHIVE_REGISTRY_KEY = r"Software\Classes\SystemFileAssociations\{ext}\shell\InstallSourceMod"

ARCHIVE_EXTENSIONS = [
    ".zip", ".7z", ".rar",
]


def reg_string(value: str) -> str:
    """Format a Python string as a quoted .reg string value."""
    return '"' + value.replace("\\", "\\\\").replace('"', '\\"') + '"'


def create_registry_key(key, menu_name, exe_path):
    command = f'"{exe_path}" "%1"'

    return (
        f"[HKEY_CURRENT_USER\\{key}]\n"
        f"@={reg_string(menu_name)}\n"
        f'"Icon"={reg_string(str(exe_path))}\n\n'
        f"[HKEY_CURRENT_USER\\{key}\\command]\n"
        f"@={reg_string(command)}\n\n"
    )


def main():
    if getattr(sys, 'frozen', False):
        output_dir = Path(sys.executable).resolve().parent
    else:
        output_dir = Path(__file__).resolve().parent

    exe_path = output_dir / APP_EXE_NAME
    archive_exe_path = output_dir / ARCHIVE_EXE_NAME

    if not exe_path.is_file():
        print(f"Could not find: {exe_path}")
        input("Press Enter to exit...")
        return

    if not archive_exe_path.is_file():
        print(f"Could not find: {archive_exe_path}")
        input("Press Enter to exit...")
        return

    archive_keys = [
        ARCHIVE_REGISTRY_KEY.format(ext=ext)
        for ext in ARCHIVE_EXTENSIONS
    ]

    install_contents = (
        "Windows Registry Editor Version 5.00\n\n"
        + create_registry_key(REGISTRY_KEY, MENU_NAME, exe_path)
        + "".join(
            create_registry_key(key, ARCHIVE_MENU_NAME, archive_exe_path)
            for key in archive_keys
        )
    )

    remove_contents = (
        "Windows Registry Editor Version 5.00\n\n"
        + "".join(
            f"[-HKEY_CURRENT_USER\\{key}]\n"
            for key in [REGISTRY_KEY, *archive_keys]
        )
    )

    install_file = output_dir / "install_context_menu.reg"
    remove_file = output_dir / "remove_context_menu.reg"

    install_file.write_text(install_contents, encoding="utf-16")
    remove_file.write_text(remove_contents, encoding="utf-16")

    print("Registry files created successfully:")
    print(f"  {install_file}")
    print(f"  {remove_file}")

    print("\nRun install_context_menu.reg to add the context menus.")
    print("Run remove_context_menu.reg to remove them.")

    input("\nPress Enter to exit...")


main()