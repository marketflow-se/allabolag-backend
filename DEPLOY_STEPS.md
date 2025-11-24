# Deploy to Railway - Step by Step

## Option 1: Using Railway Web Dashboard (Easiest)

1. **Go to Railway**: https://railway.app
2. **Sign up/Login** (you can use GitHub to sign in)
3. **Create New Project**:
   - Click "New Project"
   - Select "Deploy from GitHub repo"
   - If your repo isn't on GitHub yet, select "Empty Project" first
4. **Connect Repository**:
   - If using GitHub: Select your repository
   - If not on GitHub: You'll need to push to GitHub first (see below)
5. **Railway will automatically**:
   - Detect Python
   - Install dependencies from `requirements.txt`
   - Deploy your app
6. **Get your URL**:
   - Railway will give you a URL like: `https://your-app.railway.app`
   - Copy this URL

## Option 2: Using Railway CLI

```bash
# Install Railway CLI
brew install railway

# Login
railway login

# Initialize in your backend directory
cd /Users/a417468/Dev/repositories/allabolag-backend
railway init

# Deploy
railway up
```

## After Deployment

1. **Get your Railway URL** (e.g., `https://allabolag-backend.railway.app`)
2. **Configure Supabase Edge Function**:
   - Go to: https://supabase.com/dashboard/project/domeuclynocfunrkqqff/functions
   - Click on `fetch-allabolag`
   - Go to **Settings** tab
   - Add environment variable:
     - **Key**: `ALLABOLAG_BACKEND_URL`
     - **Value**: `https://your-app.railway.app` (your Railway URL)
   - Click **Save**
3. **Test it**: Navigate to `/companies/556613-3152` in your app!

## If You Need to Push to GitHub First

```bash
cd /Users/a417468/Dev/repositories/allabolag-backend

# Initialize git (if not already)
git init

# Add files
git add .

# Commit
git commit -m "Initial commit: Allabolag backend"

# Create repo on GitHub, then:
git remote add origin https://github.com/yourusername/allabolag-backend.git
git push -u origin main
```

Then use Option 1 above to connect it to Railway.

