@echo off
echo ========================================
echo Push to GitHub - Setup Script
echo ========================================
echo.
echo This script will help you push your code to GitHub.
echo.
echo IMPORTANT: You must create a GitHub repository first!
echo 1. Go to: https://github.com/new
echo 2. Create a new repository (make it PUBLIC)
echo 3. DO NOT initialize with README, .gitignore, or license
echo 4. Copy the repository URL
echo.
set /p REPO_URL="Enter your GitHub repository URL (e.g., https://github.com/username/repo-name.git): "

if "%REO_URL%"=="" (
    echo ERROR: Repository URL is required!
    pause
    exit /b 1
)

echo.
echo [1/3] Adding remote repository...
git remote add origin %REPO_URL%
if %errorlevel% neq 0 (
    echo WARNING: Remote might already exist. Trying to set URL...
    git remote set-url origin %REPO_URL%
)

echo [2/3] Setting branch to main...
git branch -M main

echo [3/3] Pushing to GitHub...
git push -u origin main
if %errorlevel% neq 0 (
    echo.
    echo ERROR: Push failed!
    echo.
    echo Possible reasons:
    echo - Repository doesn't exist or URL is incorrect
    echo - You need to authenticate (GitHub may prompt for credentials)
    echo - If using 2FA, you may need a Personal Access Token
    echo.
    echo For authentication help, visit:
    echo https://docs.github.com/en/get-started/getting-started-with-git/about-remote-repositories
    pause
    exit /b 1
)

echo.
echo ========================================
echo SUCCESS! Code pushed to GitHub!
echo ========================================
echo.
echo Your repository is now on GitHub!
echo You can now deploy to Streamlit Cloud.
echo.
pause

