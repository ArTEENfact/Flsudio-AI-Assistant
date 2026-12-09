@echo off
setlocal
cd /d "%~dp0" || goto :fail

if not exist "ROADMAP.md" (
    echo ERROR: ROADMAP.md not found.
    goto :fail
)
if not exist "build_roadmap.py" (
    echo ERROR: build_roadmap.py not found.
    goto :fail
)

py -3 --version >nul 2>&1
if not errorlevel 1 (
    py -3 "build_roadmap.py"
    if errorlevel 1 goto :fail
) else (
    python --version >nul 2>&1
    if errorlevel 1 (
        echo ERROR: Python 3 not found.
        goto :fail
    )
    python "build_roadmap.py"
    if errorlevel 1 goto :fail
)

if not exist "ROADMAP.html" goto :fail
start "" "%~dp0ROADMAP.html"
if errorlevel 1 goto :fail
exit /b 0

:fail
echo.
echo Roadmap update failed. Check the message above.
pause
exit /b 1
