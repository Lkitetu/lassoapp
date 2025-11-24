# 🚀 Streamlit Cloud Deployment Guide

## Step-by-Step Instructions

### 1. Prepare Your Repository

Your project is already set up with all necessary files:
- ✅ `app.py` - Main application file
- ✅ `requirements.txt` - Dependencies
- ✅ `.streamlit/config.toml` - Streamlit configuration
- ✅ `.gitignore` - Git ignore file
- ✅ `README.md` - Project documentation

### 2. Push to GitHub

If you haven't already, initialize a Git repository and push to GitHub:

```bash
# Initialize git (if not already done)
git init

# Add all files
git add .

# Commit
git commit -m "Initial commit: Lasso Path Explorer app"

# Create a new repository on GitHub, then:
git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git
git branch -M main
git push -u origin main
```

**Important**: Make sure your repository is **public** (Streamlit Cloud free tier requires public repos) or you have a paid Streamlit Cloud account.

### 3. Deploy to Streamlit Cloud

1. **Go to Streamlit Cloud**:
   - Visit [share.streamlit.io](https://share.streamlit.io)
   - Sign in with your GitHub account

2. **Create New App**:
   - Click the "New app" button
   - Select your GitHub account
   - Choose your repository from the dropdown
   - Select the branch (usually `main` or `master`)

3. **Configure App**:
   - **Main file path**: `app.py`
   - **Python version**: 3.11 (or latest available)
   - **Advanced settings**: Usually not needed, but you can add environment variables if required

4. **Deploy**:
   - Click "Deploy"
   - Wait for the build to complete (usually 1-2 minutes)

5. **Your App is Live!** 🎉
   - You'll get a URL like: `https://your-app-name.streamlit.app`
   - Share this URL with anyone!

### 4. Updating Your App

Whenever you push changes to GitHub:
- Streamlit Cloud automatically detects the changes
- It will rebuild and redeploy your app
- Your app will update within 1-2 minutes

### 5. Troubleshooting

**Build Fails?**
- Check the build logs in Streamlit Cloud dashboard
- Verify `requirements.txt` has all dependencies
- Ensure Python version compatibility

**App Crashes?**
- Check the app logs in Streamlit Cloud
- Verify your code handles errors gracefully
- Make sure all imports are in `requirements.txt`

**Slow Loading?**
- Use `@st.cache_data` for expensive operations (already implemented)
- Consider reducing dataset sizes for sample data

### 6. Custom Domain (Optional)

If you have a paid Streamlit Cloud account, you can:
- Add a custom domain
- Set up custom subdomains
- Configure advanced settings

## File Structure

```
LASSO/
├── app.py                 # Main application
├── requirements.txt       # Python dependencies
├── README.md             # Project documentation
├── DEPLOYMENT.md         # This file
├── .gitignore            # Git ignore rules
└── .streamlit/
    └── config.toml       # Streamlit configuration
```

## Quick Checklist

Before deploying, ensure:
- [ ] All files are committed to Git
- [ ] Repository is pushed to GitHub
- [ ] Repository is public (for free tier)
- [ ] `requirements.txt` includes all dependencies
- [ ] `app.py` is the main file
- [ ] No hardcoded local paths in the code
- [ ] All imports are available in requirements.txt

## Support

If you encounter issues:
1. Check Streamlit Cloud documentation: https://docs.streamlit.io/streamlit-community-cloud
2. Review build logs in your Streamlit Cloud dashboard
3. Check Streamlit community forum: https://discuss.streamlit.io

Good luck with your deployment! 🚀

