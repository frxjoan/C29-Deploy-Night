@echo off
where py >nul 2>nul
if errorlevel 1 goto pythonfallback
py -3 "%~dp0private\tools\runner.py" dora %*
exit /b %ERRORLEVEL%
:pythonfallback
python "%~dp0private\tools\runner.py" dora %*
exit /b %ERRORLEVEL%
