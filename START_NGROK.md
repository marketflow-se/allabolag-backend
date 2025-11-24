# Expose Backend with ngrok

Your Flask server is running on port **6000**.

## Steps:

1. **Install ngrok** (if not already installed):
   ```bash
   brew install ngrok
   ```

2. **In a NEW terminal window**, expose port 6000:
   ```bash
   ngrok http 6000
   ```

3. **Copy the HTTPS URL** that ngrok gives you (looks like: `https://abc123.ngrok-free.app`)

4. **Configure Supabase Edge Function**:
   - Go to: https://supabase.com/dashboard/project/domeuclynocfunrkqqff/functions
   - Click on `fetch-allabolag`
   - Go to **Settings** tab
   - Add environment variable:
     - **Key**: `ALLABOLAG_BACKEND_URL`
     - **Value**: `https://your-ngrok-url.ngrok-free.app` (the URL from step 3)
   - Click **Save**

5. **Test it**:
   - Navigate to `/companies/556613-3152` in your app
   - It should now fetch real data from allabolag!

## Note:
- Keep both terminals open (Flask server + ngrok)
- The ngrok URL changes each time you restart ngrok (unless you have a paid plan)
- For production, deploy to Railway/Heroku instead of using ngrok

