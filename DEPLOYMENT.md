# Deployment Guide - Streamlit Cloud 🚀

## Why Deploy to Streamlit Cloud?

- ✅ **100% Free** for public apps
- ✅ **HTTPS secured** automatically
- ✅ **Access from anywhere** (phone, tablet, any browser)
- ✅ **Auto-deploys** when you push to GitHub
- ✅ **No server maintenance** required

## Prerequisites

1. GitHub account (free)
2. Your code pushed to a GitHub repository
3. Streamlit Cloud account (free, sign up with GitHub)

## Step-by-Step Deployment

### Step 1: Prepare Your Repository

1. **Initialize Git** (if not done already):
```bash
cd /Users/tancredilaif/Desktop/moneyTracker
git init
```

2. **Add all files**:
```bash
git add .
```

3. **Commit**:
```bash
git commit -m "Initial commit - Money Tracker app"
```

### Step 2: Push to GitHub

1. **Create a new repository on GitHub**:
   - Go to https://github.com/new
   - Name it: `money-tracker` (or any name you prefer)
   - Make it **Private** if you want to keep it personal
   - Don't initialize with README (we have one)
   - Click "Create repository"

2. **Connect and push**:
```bash
git remote add origin https://github.com/YOUR-USERNAME/money-tracker.git
git branch -M main
git push -u origin main
```

### Step 3: Deploy on Streamlit Cloud

1. **Go to Streamlit Cloud**:
   - Visit https://share.streamlit.io
   - Click "Sign up" or "Sign in with GitHub"
   - Authorize Streamlit to access your GitHub

2. **Create a new app**:
   - Click "New app"
   - Select your repository: `YOUR-USERNAME/money-tracker`
   - Set branch: `main`
   - Set main file path: `app.py`
   - Click "Advanced settings" (optional):
     - Set Python version to 3.11 if available
   - Click "Deploy!"

3. **Wait for deployment**:
   - First deployment takes 2-5 minutes
   - You'll see logs as it installs dependencies
   - Once complete, you'll get a URL like: `https://your-username-money-tracker.streamlit.app`

### Step 4: Access Your App

Your app is now live! Share the URL with yourself and access it from:
- Your phone
- Your tablet
- Any computer with internet

## Important Security Considerations

### ⚠️ Privacy Warning

When you deploy to Streamlit Cloud:
- Your app runs on Streamlit's servers
- Files you upload go through their infrastructure
- Consider making your repository **private**

### 🔒 Best Practices

1. **Private Repository**: Make your GitHub repo private
2. **Don't commit data**: The `.gitignore` already excludes `.xlsx` and `.csv` files
3. **Use locally for sensitive data**: For maximum privacy, keep using the local version
4. **Public deployment**: Only deploy if you're comfortable with the privacy implications

## Configuration Options

### Custom Domain (Optional)

Streamlit Cloud provides a free subdomain, but you can use your own:
- Requires a paid Streamlit plan
- Or use a service like Cloudflare to proxy

### Environment Variables (If needed)

If you add features that need API keys:
1. Go to your app settings on Streamlit Cloud
2. Add secrets in the "Secrets" section
3. Access them in code with `st.secrets["KEY_NAME"]`

### Python Version

To specify Python 3.11:
1. Create a file `.streamlit/config.toml`:
```toml
[server]
headless = true
port = 8501

[browser]
gatherUsageStats = false
```

2. Create a file `runtime.txt` (optional):
```
python-3.11
```

## Updating Your Deployed App

Streamlit Cloud automatically redeploys when you push to GitHub:

```bash
# Make changes to your code
# Then:
git add .
git commit -m "Updated categorization logic"
git push
```

The app will automatically rebuild and redeploy!

## Troubleshooting Deployment

### Problem: Requirements installation fails
**Solution**: 
- Check `requirements.txt` for typos
- Pin versions: `package==1.2.3` instead of `package`
- Check Streamlit Cloud logs for specific errors

### Problem: App crashes on startup
**Solution**:
- Check the logs in Streamlit Cloud dashboard
- Common issue: Missing file paths (use relative paths in code)
- Test locally first: `streamlit run app.py`

### Problem: App is slow
**Solution**:
- Streamlit Cloud free tier has limited resources
- Optimize data processing (cache with `@st.cache_data`)
- Consider upgrading to paid tier for better performance

## Performance Optimization

Add caching to your functions in `data_processor.py`:

```python
import streamlit as st

@st.cache_data
def load_and_process_data(uploaded_file, skip_rows=27):
    # ... existing code ...
```

This prevents reprocessing data on every interaction.

## Alternative: Deploy Locally with Public URL

If you want to keep everything local but access from other devices:

### Option 1: ngrok (Easiest)
```bash
# Install ngrok
brew install ngrok

# Run your app
streamlit run app.py

# In another terminal:
ngrok http 8501

# Get a public URL like: https://abc123.ngrok.io
```

### Option 2: Tailscale (Most Secure)
```bash
# Install Tailscale
brew install tailscale

# Connect devices to your Tailscale network
# Access via: http://192.168.1.6:8501 from any connected device
```

## Cost Considerations

### Free Tier (Streamlit Cloud)
- ✅ Unlimited public apps
- ✅ 1 GB RAM per app
- ✅ Auto-sleep after inactivity (wakes on access)
- ❌ Limited to public repos (or 1 private repo)

### Paid Tier (~$20/month)
- ✅ Private repositories
- ✅ More RAM (up to 16 GB)
- ✅ Faster performance
- ✅ Priority support

### Self-Hosting (Free but requires work)
- Deploy to your own server (DigitalOcean, AWS, etc.)
- More control, more responsibility
- Requires Docker knowledge

## Recommended Approach

### For Maximum Privacy:
**Use the local version** - Keep it on your computer only

### For Convenience:
**Deploy to Streamlit Cloud** - Private repo, convenient access from anywhere

### For Learning:
**Deploy a demo version** - Use with sample data (not your real statements)

## Sample .streamlit/config.toml

Create this file for better defaults:

```toml
[server]
headless = true
port = 8501
enableCORS = false
enableXsrfProtection = true

[browser]
gatherUsageStats = false
serverAddress = "localhost"
serverPort = 8501

[theme]
primaryColor = "#1f77b4"
backgroundColor = "#ffffff"
secondaryBackgroundColor = "#f0f2f6"
textColor = "#262730"
font = "sans serif"
```

## Questions?

- **Streamlit Cloud Docs**: https://docs.streamlit.io/streamlit-community-cloud
- **GitHub Help**: https://docs.github.com
- **Deployment Issues**: Check Streamlit Cloud app logs

---

**Ready to deploy?** Just follow Steps 1-3 above! 🎉

**Prefer to keep it local?** No problem - the app works great locally too! 💻
