@echo off
cd /d "%~dp0"
python build-site.py
set "BUILD_STATUS=%ERRORLEVEL%"
pause
exit /b %BUILD_STATUS%
