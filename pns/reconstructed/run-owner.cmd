@echo off
setlocal
set "ROOT=%~dp0"
set "PYTHONPATH=%ROOT%"

if not exist "%ROOT%.venv\Scripts\python.exe" (
  echo Project Python not found: "%ROOT%.venv\Scripts\python.exe" 1>&2
  exit /b 2
)

"%ROOT%.venv\Scripts\python.exe" -B -m pns_minigamer %*
set "EXIT_CODE=%ERRORLEVEL%"
endlocal & exit /b %EXIT_CODE%
