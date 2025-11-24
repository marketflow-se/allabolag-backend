# Allabolag Backend

Python backend service that uses the allabolag package to fetch company data.

## Setup

1. **Activate virtual environment:**
   ```bash
   source venv/bin/activate
   ```

2. **Install dependencies (if not already done):**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the server:**
   ```bash
   python app.py
   ```

   The server will start on `http://localhost:5000`

## Test

```bash
# Health check
curl http://localhost:5000/health

# Get company data
curl http://localhost:5000/company/5590712807
```

## Expose with ngrok

To make it accessible from Supabase Edge Function:

```bash
# Install ngrok if needed
brew install ngrok

# Expose local server
ngrok http 5000
```

Then use the ngrok URL (e.g., `https://abc123.ngrok.io`) in Supabase Edge Function settings as `ALLABOLAG_BACKEND_URL`.

## Deploy to Production

You can deploy this to:
- **Railway**: Just push the code, it auto-detects Python
- **Heroku**: Use the included `Procfile`
- **Render**: Connect your repo
- **Fly.io**: Use their Python template

