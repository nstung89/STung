@echo off
echo ========================================================
echo    Exercise Reminder Alarm - Enhanced with 5-Min Repeat
echo ========================================================
echo.
echo Features:
echo - Customizable alarm time
echo - 5-minute repeat reminders
echo - Windows toast notifications
echo - Exercise suggestions
echo.

REM Try to find and run Python
echo Searching for Python installation...

REM Check if Python is in PATH
python --version >nul 2>&1
if %errorlevel% == 0 (
    echo Found: python command
    python customizable_alarm_app.py
    goto :success
)

REM Try py launcher
py --version >nul 2>&1
if %errorlevel% == 0 (
    echo Found: py launcher
    py customizable_alarm_app.py
    goto :success
)

REM Check Microsoft Store Python installation
if exist "%LOCALAPPDATA%\Microsoft\WindowsApps\python.exe" (
    echo Found: Microsoft Store Python
    "%LOCALAPPDATA%\Microsoft\WindowsApps\python.exe" customizable_alarm_app.py
    goto :success
)

REM Check common installation paths
for %%P in (
    "C:\Python312\python.exe"
    "C:\Python311\python.exe"
    "C:\Python310\python.exe"
    "C:\Program Files\Python312\python.exe"
    "C:\Program Files\Python311\python.exe"
    "C:\Program Files (x86)\Python312\python.exe"
    "C:\Program Files (x86)\Python311\python.exe"
) do (
    if exist %%P (
        echo Found: %%P
        %%P customizable_alarm_app.py
        goto :success
    )
)

REM Python not found
echo.
echo ❌ ERROR: Python not found!
echo.
echo 📦 To install Python:
echo.
echo Option 1 - Microsoft Store (Recommended):
echo   1. Press Win + R, type 'ms-windows-store:'
echo   2. Search for "Python 3.12"
echo   3. Click "Get" to install
echo.
echo Option 2 - Official Website:
echo   1. Visit: https://www.python.org/downloads/
echo   2. Download Python 3.11+ for Windows
echo   3. Run installer and check "Add Python to PATH"
echo.
echo Then run this script again!
echo.
pause
goto :end

:success
echo.
echo ✅ Application closed successfully.
pause

:end