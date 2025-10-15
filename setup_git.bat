@echo off
echo ==========================================
echo   GitHub Copilot Training - Git Setup
echo ==========================================
echo.

REM Check if Git is available
echo Checking Git installation...
git --version >nul 2>&1
if %errorlevel% neq 0 (
    echo X Git is not installed or not in PATH
    echo.
    echo Please install Git first:
    echo 1. Download from: https://git-scm.com/download/windows
    echo 2. Or use: winget install Git.Git
    echo 3. Restart your terminal and run this script again
    echo.
    pause
    exit /b 1
)

echo ✓ Git is available
echo.

REM Initialize repository if not already done
if not exist ".git" (
    echo Initializing Git repository...
    git init
) else (
    echo Git repository already exists
)

REM Configure Git user (change these if needed)
echo Setting up Git configuration...
git config user.name "STung"
git config user.email "nstung89@example.com"

REM Create .gitignore if it doesn't exist
if not exist ".gitignore" (
    echo Creating .gitignore...
    (
        echo # Python
        echo __pycache__/
        echo *.py[cod]
        echo *$py.class
        echo *.so
        echo .Python
        echo env/
        echo venv/
        echo ENV/
        echo env.bak/
        echo venv.bak/
        echo.
        echo # Logs
        echo *.log
        echo.
        echo # IDE
        echo .vscode/
        echo .idea/
        echo *.swp
        echo *.swo
        echo.
        echo # OS
        echo .DS_Store
        echo Thumbs.db
        echo .DS_Store?
        echo ._*
        echo .Spotlight-V100
        echo .Trashes
        echo ehthumbs.db
        echo.
        echo # Project specific
        echo exercise_alarm.log
    ) > .gitignore
)

REM Add all files
echo Adding files to Git...
git add .

REM Commit initial changes
echo Creating initial commit...
git commit -m "Initial commit: GitHub Copilot Training workspace with enhanced alarm app

Features added:
- Complete training workspace structure
- Customizable exercise reminder alarm
- 5-minute repeat functionality
- Windows toast notifications
- Multiple tutorials and exercises
- Comprehensive documentation"

REM Add remote origin
echo Adding remote origin...
git remote add origin https://github.com/nstung89/STung.git
if %errorlevel% neq 0 (
    echo Remote origin already exists, updating...
    git remote set-url origin https://github.com/nstung89/STung.git
)

REM Rename branch to main
echo Setting up main branch...
git branch -M main

REM Push to GitHub
echo Pushing to GitHub...
git push -u origin main

if %errorlevel% == 0 (
    echo.
    echo ✓ Successfully pushed to GitHub!
    echo Repository URL: https://github.com/nstung89/STung
    echo.
    echo Project structure uploaded:
    echo   ├── .github/copilot-instructions.md
    echo   ├── README.md
    echo   ├── examples/
    echo   ├── tutorials/
    echo   ├── exercises/
    echo   ├── resources/
    echo   └── projects/alarm-app/
    echo       ├── customizable_alarm_app.py ^(Enhanced with 5-min repeat^)
    echo       ├── windows_alarm_app.py ^(Original version^)
    echo       ├── start_enhanced_alarm.bat ^(Easy launcher^)
    echo       └── README.md ^(Detailed documentation^)
) else (
    echo.
    echo X Error pushing to GitHub
    echo Please check your GitHub credentials and repository access
    echo You may need to authenticate with GitHub first
)

echo.
pause