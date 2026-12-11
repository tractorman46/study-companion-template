@echo off
rem Double-click to start Study Companion. Close this window to stop the app.
cd /d "%~dp0"
title Study Companion
where uv >nul 2>nul
if not errorlevel 1 goto run
if not exist "%USERPROFILE%\.local\bin\uv.exe" goto nouv
set "PATH=%USERPROFILE%\.local\bin;%PATH%"

:run
uv run study %*
if errorlevel 1 goto failed
exit /b 0

:nouv
echo uv is not installed. See README.md, "One-time setup: Windows desktop", step 3.
pause
exit /b 1

:failed
echo.
echo Study Companion stopped with an error. Copy the text above into Claude Code.
pause
exit /b 1
