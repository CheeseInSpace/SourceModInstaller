cd "%~dp0"
python -m PyInstaller build.spec
python -m PyInstaller context_menu_build.spec
python -m PyInstaller file_extract_build.spec