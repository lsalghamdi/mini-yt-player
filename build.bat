@echo off
REM Builds MiniPlayer.exe with mpv and yt-dlp packed inside.
REM Put this file next to pip_player.py and double-click it (or run it in a terminal).
cd /d "%~dp0"

set PY=C:\Users\lsg97\AppData\Local\Programs\Python\Python314\python.exe
set MPV=C:\Program Files\MPV Player\mpv.exe

echo Installing PyInstaller...
"%PY%" -m pip install -U pyinstaller || goto :fail

echo Downloading standalone yt-dlp.exe...
powershell -NoProfile -Command "Invoke-WebRequest https://github.com/yt-dlp/yt-dlp/releases/latest/download/yt-dlp.exe -OutFile yt-dlp.exe" || goto :fail

echo Building MiniPlayer.exe...
"%PY%" -m PyInstaller --onefile --noconsole --name MiniPlayer ^
  --add-binary "%MPV%;." ^
  --add-binary "yt-dlp.exe;." ^
  pip_player.py || goto :fail

echo.
echo Done: dist\MiniPlayer.exe
pause
exit /b 0

:fail
echo.
echo Build failed - see the message above.
pause
exit /b 1
