@echo off
setlocal
pushd "%~dp0.." || goto folder_error

python scripts/release.py check
if errorlevel 1 goto check_error

git push
if errorlevel 1 goto push_error

echo.
echo Push complete.
popd
pause
exit /b 0

:folder_error
echo Could not open the skill repository.
pause
exit /b 1

:check_error
echo.
echo The release check failed. No push was attempted.
popd
pause
exit /b 1

:push_error
echo.
echo Git could not push the commits. Check the message above.
popd
pause
exit /b 1