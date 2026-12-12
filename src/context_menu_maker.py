from pathlib import Path
import sys

# Change this to the name of your compiled PyInstaller executable.
APP_EXE_NAME = "SourceMod Installer.exe"

# Name shown when right-clicking a folder.
MENU_NAME = "Install Source Mod"

# Keep this identifier the same in both generated registry files.
REGISTRY_KEY = r"Software\Classes\Directory\shell\InstallSourceMod"


def reg_string(value: str) -> str:
    """Format a Python string as a quoted .reg string value."""
    return '"' + value.replace("\\", "\\\\").replace('"', '\\"') + '"'


def main():
    # The executable is expected to be in the same directory as this script.
    if getattr(sys, 'frozen', False):
        output_dir = Path(sys.executable).resolve().parent
    else:
        output_dir = Path(__file__).resolve().parent
    exe_path = output_dir / APP_EXE_NAME

    if not exe_path.is_file():
        print(f"Could not find: {exe_path}")
        input("Press Enter to exit...")
        return

    # Registry command: "full path to exe" "%1"
    command = f'"{exe_path}" "%1"'

    install_contents = (
        "Windows Registry Editor Version 5.00\n\n"
        f"[HKEY_CURRENT_USER\\{REGISTRY_KEY}]\n"
        f"@={reg_string(MENU_NAME)}\n"
        f'"Icon"={reg_string(str(exe_path))}\n\n'
        f"[HKEY_CURRENT_USER\\{REGISTRY_KEY}\\command]\n"
        f"@={reg_string(command)}\n"
    )

    remove_contents = (
        "Windows Registry Editor Version 5.00\n\n"
        f"[-HKEY_CURRENT_USER\\{REGISTRY_KEY}]\n"
    )

    install_file = output_dir / "install_context_menu.reg"
    remove_file = output_dir / "remove_context_menu.reg"

    install_file.write_text(install_contents, encoding="utf-16")
    remove_file.write_text(remove_contents, encoding="utf-16")

    print("Registry files created successfully:")
    print(f"  {install_file}")
    print(f"  {remove_file}")
    print("\nRun install_context_menu.reg to add the context menu.")
    print("Run remove_context_menu.reg to remove it.")

    input("\nPress Enter to exit...")


if __name__ == "__main__":
    main()
