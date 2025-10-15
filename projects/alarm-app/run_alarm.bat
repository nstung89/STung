@echo off
echo Exercise Reminder Alarm - Customizable Time Version
echo ====================================================

:: Try different Python commands
echo Trying to find Python installation...

python --version >nul 2>&1
if %errorlevel% == 0 (
    echo Found python command, starting application...
    python customizable_alarm_app.py
    goto :end
)

py --version >nul 2>&1
if %errorlevel% == 0 (
    echo Found py command, starting application...
    py customizable_alarm_app.py
    goto :end
)

:: Check for Python in common install locations
if exist "C:\Python312\python.exe" (
    echo Found Python in C:\Python312\, starting application...
    "C:\Python312\python.exe" customizable_alarm_app.py
    goto :end
)

if exist "C:\Program Files\Python312\python.exe" (
    echo Found Python in Program Files, starting application...
    "C:\Program Files\Python312\python.exe" customizable_alarm_app.py
    goto :end
)

:: Python not found
echo.
echo ERROR: Python not found!
echo.
echo Please install Python first:
echo 1. Open Microsoft Store
echo 2. Search for "Python 3.12"
echo 3. Click "Get" to install
echo 4. Restart this script
echo.
echo Or download from: https://www.python.org/downloads/
echo.
pause

:end
echo.
echo Application closed. Press any key to exit...
pause >nul