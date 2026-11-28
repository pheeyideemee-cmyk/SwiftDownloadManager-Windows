@echo off
setlocal
cd /d "%~dp0"
py -m pip install --upgrade pip
py -m pip install pyinstaller
py -m PyInstaller --noconfirm --clean --onefile --windowed --name SwiftDownloadManager app\swift_download_manager.py
py -m PyInstaller --noconfirm --clean --onefile --name SwiftDMNativeHost app\native_host.py
if not exist "%LOCALAPPDATA%\Programs\SwiftDownloadManager" mkdir "%LOCALAPPDATA%\Programs\SwiftDownloadManager"
copy /Y dist\SwiftDownloadManager.exe "%LOCALAPPDATA%\Programs\SwiftDownloadManager\"
copy /Y dist\SwiftDMNativeHost.exe "%LOCALAPPDATA%\Programs\SwiftDownloadManager\"
echo.
echo Build complete. EXE files are in dist and installed under LocalAppData.
echo Next: open PowerShell in installer folder and run .\register_native_host.ps1
pause
