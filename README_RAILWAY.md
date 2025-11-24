# Deploy to Railway

## Quick Deploy Steps

1. **Install Railway CLI** (optional, but helpful):
   ```bash
   brew install railway
   ```

2. **Login to Railway**:
   ```bash
   railway login
   ```

3. **Initialize Railway project**:
   ```bash
   cd /Users/a417468/Dev/repositories/allabolag-backend
   railway init
   ```

4. **Deploy**:
   ```bash
   railway up
   ```

## Or Use Railway Web Dashboard

1. Go to https://railway.app
2. Sign up/login
3. Click "New Project"
4. Select "Deploy from GitHub repo" (if you push to GitHub)
   OR
   Select "Empty Project" → "Add Service" → "GitHub Repo"
5. Connect your repository
6. Railway will auto-detect Python and deploy

## After Deployment

1. Railway will give you a URL like: `https://your-app.railway.app`
2. Go to Supabase Dashboard → Edge Functions → `fetch-allabolag` → Settings
3. Add environment variable:
   - **Key**: `ALLABOLAG_BACKEND_URL`
   - **Value**: `https://your-app.railway.app`
4. Test it!

## Environment Variables

Railway will automatically:
- Install Python dependencies from `requirements.txt`
- Run `python app.py` on startup
- Assign a PORT automatically (the app uses `os.environ.get('PORT', 6000)`)

No additional configuration needed!

