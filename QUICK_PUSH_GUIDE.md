# Quick Guide: Push to GitHub (Lkitetu/lassoapp)

## Your Repository
- **URL**: https://github.com/Lkitetu/lassoapp
- **Username**: Lkitetu
- **Repo Name**: lassoapp

## Method 1: Install Git and Use Script (5 minutes)

### Step 1: Install Git
1. Download: https://git-scm.com/download/win
2. Run installer (use default settings)
3. **Restart PowerShell/Terminal**

### Step 2: Run the Push Script
Open PowerShell in this folder and run:
```powershell
.\push_to_github.ps1
```

That's it! The script will:
- Initialize git
- Add all files
- Commit
- Push to https://github.com/Lkitetu/lassoapp

---

## Method 2: GitHub Web Interface (No Git Needed)

If you don't want to install Git right now:

1. **Go to your repository**: https://github.com/Lkitetu/lassoapp

2. **Click "uploading an existing file"** (or the "+" button → "upload files")

3. **Upload these files** (drag and drop or click to select):
   - `app.py`
   - `requirements.txt`
   - `README.md`
   - `DEPLOYMENT.md`
   - `.gitignore`
   - `.streamlit/config.toml` (you may need to show hidden files in Windows)

4. **Scroll down and click "Commit changes"**

**Note**: You may need to show hidden files to see `.streamlit` folder:
- In File Explorer: View → Show → Hidden items

---

## Files to Upload

Make sure you upload ALL of these:
- ✅ `app.py` (main application)
- ✅ `requirements.txt` (dependencies)
- ✅ `README.md` (documentation)
- ✅ `DEPLOYMENT.md` (deployment guide)
- ✅ `.gitignore` (git ignore rules)
- ✅ `.streamlit/config.toml` (Streamlit config)

---

## After Uploading

Once files are on GitHub, deploy to Streamlit Cloud:

1. Go to: https://share.streamlit.io
2. Sign in with GitHub
3. Click "New app"
4. Repository: **Lkitetu/lassoapp**
5. Branch: **main**
6. Main file: **app.py**
7. Click "Deploy"!

Your app will be live in 1-2 minutes! 🚀

