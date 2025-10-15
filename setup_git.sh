#!/bin/bash
# Git Setup Script for GitHub Copilot Training Project
# Run this script after Git is installed and available in PATH

echo "=========================================="
echo "  GitHub Copilot Training - Git Setup"
echo "=========================================="
echo

# Check if Git is available
echo "Checking Git installation..."
git --version
if [ $? -ne 0 ]; then
    echo "❌ Git is not installed or not in PATH"
    echo "Please install Git first:"
    echo "1. Download from: https://git-scm.com/download/windows"
    echo "2. Or use: winget install Git.Git"
    echo "3. Restart your terminal"
    exit 1
fi

echo "✅ Git is available"
echo

# Initialize repository if not already done
if [ ! -d ".git" ]; then
    echo "📁 Initializing Git repository..."
    git init
else
    echo "📁 Git repository already exists"
fi

# Configure Git user (you may need to change these)
echo "⚙️  Setting up Git configuration..."
git config user.name "STung"
git config user.email "nstung89@example.com"

# Add all files
echo "📋 Adding files to Git..."
git add .

# Create .gitignore if it doesn't exist
if [ ! -f ".gitignore" ]; then
    echo "📄 Creating .gitignore..."
    cat > .gitignore << 'EOF'
# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
env/
venv/
ENV/
env.bak/
venv.bak/

# Logs
*.log

# IDE
.vscode/
.idea/
*.swp
*.swo

# OS
.DS_Store
Thumbs.db
.DS_Store?
._*
.Spotlight-V100
.Trashes
ehthumbs.db

# Project specific
exercise_alarm.log
EOF
fi

# Commit initial changes
echo "💾 Creating initial commit..."
git add .
git commit -m "Initial commit: GitHub Copilot Training workspace with enhanced alarm app

Features added:
- Complete training workspace structure
- Customizable exercise reminder alarm
- 5-minute repeat functionality
- Windows toast notifications
- Multiple tutorials and exercises
- Comprehensive documentation"

# Add remote origin
echo "🔗 Adding remote origin..."
git remote add origin https://github.com/nstung89/STung.git

# Rename branch to main
echo "🌿 Setting up main branch..."
git branch -M main

# Push to GitHub
echo "🚀 Pushing to GitHub..."
git push -u origin main

echo
echo "✅ Successfully pushed to GitHub!"
echo "🌐 Repository URL: https://github.com/nstung89/STung"
echo
echo "📁 Project structure uploaded:"
echo "  ├── .github/copilot-instructions.md"
echo "  ├── README.md"
echo "  ├── examples/"
echo "  ├── tutorials/"
echo "  ├── exercises/"
echo "  ├── resources/"
echo "  └── projects/alarm-app/"
echo "      ├── customizable_alarm_app.py (Enhanced with 5-min repeat)"
echo "      ├── windows_alarm_app.py (Original version)"
echo "      ├── start_enhanced_alarm.bat (Easy launcher)"
echo "      └── README.md (Detailed documentation)"
echo