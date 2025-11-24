# ngrok Authentication Setup

ngrok needs to be authenticated to work. You have two options:

## Option 1: Sign up for free ngrok account (Recommended)

1. Go to https://dashboard.ngrok.com/signup
2. Sign up for a free account
3. Get your authtoken from: https://dashboard.ngrok.com/get-started/your-authtoken
4. Run:
   ```bash
   ngrok config add-authtoken YOUR_AUTH_TOKEN
   ```
5. Then run: `ngrok http 6000`

## Option 2: Use ngrok without account (Limited)

For testing, you can try running ngrok without authentication, but it may have limitations.

## After Authentication

Once authenticated, you should see:
```
Session Status                online
Account                       your-email@example.com
Forwarding                    https://abc123.ngrok-free.app -> http://localhost:6000
```

Then use the `https://abc123.ngrok-free.app` URL in your Supabase Edge Function settings.

