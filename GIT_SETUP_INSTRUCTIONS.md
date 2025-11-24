# Git Setup Instructions

## Option 1: Install Git and Use Scripts (Recommended)

### Step 1: Install Git

1. Download Git for Windows: https://git-scm.com/download/win
2. Run the installer (use default settings)
3. Restart your terminal/PowerShell

### Step 2: Run the Setup Scripts

1. **First, initialize and commit locally:**
   ```bash
   setup_git.bat
   ```

2. **Create a GitHub Repository:**
   - Go to https://github.com/new
   - Repository name: `lasso-path-explorer` (or any name you like)
   - Make it **PUBLIC** (required for free Streamlit Cloud)
   - **DO NOT** check "Initialize with README"
   - Click "Create repository"

3. **Push to GitHub:**
   ```bash
   setup_push.bat
   ```
   - Enter your repository URL when prompted
   - Example: `https://github.com/yourusername/lasso-path-explorer.git`

---

## Option 2: Manual Git Commands

If you prefer to run commands manually:

```bash
# 1. Initialize git
git init

# 2. Add all files
git add .

# 3. Create initial commit
git commit -m "Initial commit: Lasso Path Explorer"

# 4. Create repository on GitHub.com first, then:
git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git
git branch -M main
git push -u origin main
```

---

## Option 3: GitHub Desktop (GUI)

1. Download GitHub Desktop: https://desktop.github.com/
2. Install and sign in with your GitHub account
3. Click "File" → "Add Local Repository"
4. Select your `LASSO` folder
5. Click "Publish repository" to create and push to GitHub

---

## Option 4: GitHub Web Interface (No Git Required)

If you don't want to install Git:

1. Go to https://github.com/new
2. Create a new repository (make it PUBLIC)
3. After creating, click "uploading an existing file"
4. Drag and drop all files from your `LASSO` folder:
   - `app.py`
   - `requirements.txt`
   - `README.md`
   - `DEPLOYMENT.md`
   - `.gitignore`
   - `.streamlit/config.toml` (you may need to show hidden files)
5. Commit the files

**Note:** This method works but you won't be able to easily update the app later. Installing Git is recommended.

---

## Authentication Issues?

If you get authentication errors when pushing:

1. **Use Personal Access Token (if 2FA enabled):**
   - Go to GitHub Settings → Developer settings → Personal access tokens
   - Generate a new token with `repo` permissions
   - Use the token as your password when pushing

2. **Or use SSH:**
   - Set up SSH keys: https://docs.github.com/en/authentication/connecting-to-github-with-ssh
   - Use SSH URL: `git@github.com:username/repo.git`

---

## After Pushing to GitHub

Once your code is on GitHub, you can deploy to Streamlit Cloud:

1. Go to https://share.streamlit.io
2. Sign in with GitHub
3. Click "New app"
4. Select your repository
5. Set main file to: `app.py`
6. Deploy!

---

## Need Help?

- Git documentation: https://git-scm.com/doc
- GitHub help: https://docs.github.com
- Streamlit Cloud: https://docs.streamlit.io/streamlit-community-cloud

