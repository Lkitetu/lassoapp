# PowerShell script to push to GitHub
# Repository: https://github.com/Lkitetu/lassoapp

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "Pushing Lasso Path Explorer to GitHub" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# Check if git is installed
try {
    $gitVersion = git --version 2>&1
    Write-Host "Git found: $gitVersion" -ForegroundColor Green
} catch {
    Write-Host "ERROR: Git is not installed!" -ForegroundColor Red
    Write-Host ""
    Write-Host "Please install Git first:" -ForegroundColor Yellow
    Write-Host "1. Download from: https://git-scm.com/download/win" -ForegroundColor Yellow
    Write-Host "2. Run the installer" -ForegroundColor Yellow
    Write-Host "3. Restart PowerShell and run this script again" -ForegroundColor Yellow
    Write-Host ""
    Write-Host "OR use the GitHub web interface:" -ForegroundColor Yellow
    Write-Host "1. Go to: https://github.com/Lkitetu/lassoapp" -ForegroundColor Yellow
    Write-Host "2. Click 'uploading an existing file'" -ForegroundColor Yellow
    Write-Host "3. Upload all files from this folder" -ForegroundColor Yellow
    exit 1
}

# Repository URL
$repoUrl = "https://github.com/Lkitetu/lassoapp.git"

Write-Host "[1/5] Checking git status..." -ForegroundColor Cyan
$gitStatus = git status 2>&1

if ($LASTEXITCODE -ne 0) {
    Write-Host "[2/5] Initializing git repository..." -ForegroundColor Cyan
    git init
    if ($LASTEXITCODE -ne 0) {
        Write-Host "ERROR: Failed to initialize git" -ForegroundColor Red
        exit 1
    }
} else {
    Write-Host "Git repository already initialized" -ForegroundColor Green
}

Write-Host "[3/5] Adding all files..." -ForegroundColor Cyan
git add .
if ($LASTEXITCODE -ne 0) {
    Write-Host "ERROR: Failed to add files" -ForegroundColor Red
    exit 1
}

Write-Host "[4/5] Creating commit..." -ForegroundColor Cyan
git commit -m "Initial commit: Lasso Path Explorer app"
if ($LASTEXITCODE -ne 0) {
    Write-Host "WARNING: No changes to commit or commit already exists" -ForegroundColor Yellow
}

Write-Host "[5/5] Setting up remote and pushing..." -ForegroundColor Cyan

# Check if remote exists
$remoteCheck = git remote get-url origin 2>&1
if ($LASTEXITCODE -eq 0) {
    Write-Host "Remote 'origin' already exists. Updating URL..." -ForegroundColor Yellow
    git remote set-url origin $repoUrl
} else {
    Write-Host "Adding remote 'origin'..." -ForegroundColor Cyan
    git remote add origin $repoUrl
}

# Set branch to main
git branch -M main

# Push to GitHub
Write-Host "Pushing to GitHub..." -ForegroundColor Cyan
Write-Host "You may be prompted for GitHub credentials." -ForegroundColor Yellow
Write-Host ""

git push -u origin main

if ($LASTEXITCODE -eq 0) {
    Write-Host ""
    Write-Host "========================================" -ForegroundColor Green
    Write-Host "SUCCESS! Code pushed to GitHub!" -ForegroundColor Green
    Write-Host "========================================" -ForegroundColor Green
    Write-Host ""
    Write-Host "Your app is now at: https://github.com/Lkitetu/lassoapp" -ForegroundColor Cyan
    Write-Host ""
    Write-Host "Next step: Deploy to Streamlit Cloud!" -ForegroundColor Yellow
    Write-Host "1. Go to: https://share.streamlit.io" -ForegroundColor Yellow
    Write-Host "2. Sign in with GitHub" -ForegroundColor Yellow
    Write-Host "3. Click 'New app'" -ForegroundColor Yellow
    Write-Host "4. Select repository: Lkitetu/lassoapp" -ForegroundColor Yellow
    Write-Host "5. Set main file: app.py" -ForegroundColor Yellow
    Write-Host "6. Deploy!" -ForegroundColor Yellow
} else {
    Write-Host ""
    Write-Host "ERROR: Push failed!" -ForegroundColor Red
    Write-Host ""
    Write-Host "Possible reasons:" -ForegroundColor Yellow
    Write-Host "- Authentication required (GitHub will prompt for credentials)" -ForegroundColor Yellow
    Write-Host "- If using 2FA, you need a Personal Access Token" -ForegroundColor Yellow
    Write-Host "- Repository might not exist or URL is incorrect" -ForegroundColor Yellow
    Write-Host ""
    Write-Host "To create a Personal Access Token:" -ForegroundColor Cyan
    Write-Host "1. Go to: https://github.com/settings/tokens" -ForegroundColor Cyan
    Write-Host "2. Generate new token (classic)" -ForegroundColor Cyan
    Write-Host "3. Select 'repo' scope" -ForegroundColor Cyan
    Write-Host "4. Copy token and use it as password when pushing" -ForegroundColor Cyan
}

