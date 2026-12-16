import json
import os
import webbrowser
from urllib.parse import urlencode

import requests
from dotenv import load_dotenv

# a. load the ID and secret from .env
load_dotenv()
client_id = os.getenv("STRAVA_CLIENT_ID")
client_secret = os.getenv("STRAVA_CLIENT_SECRET")
if not client_id or not client_secret:
    raise SystemExit("Missing STRAVA_CLIENT_ID or STRAVA_CLIENT_SECRET in .env")

# open the Strava login page so I can click Authorize
auth_url = "https://www.strava.com/oauth/authorize?" + urlencode({
    "client_id": client_id,
    "response_type": "code",
    "redirect_uri": "http://localhost:8000/auth/strava/callback",
    "approval_prompt": "force",
    "scope": "read,activity:read_all",
})
print("Opening Strava in your browser. If it doesn't open, copy this link:")
print(auth_url)
webbrowser.open(auth_url)

# b. swap the authorisation code for tokens
code = input("Paste code: ").strip()
response = requests.post(
    "https://www.strava.com/oauth/token",
    data={
        "client_id": client_id,
        "client_secret": client_secret,
        "code": code,
        "grant_type": "authorization_code",
    },
    timeout=30,
)
response.raise_for_status()
tokens = response.json()

# c. save the tokens (gitignored by *.token.json)
with open("strava.token.json", "w") as f:
    json.dump(tokens, f, indent=2)
print("Tokens saved")

# d. get activities and save the raw JSON
response = requests.get(
    "https://www.strava.com/api/v3/athlete/activities",
    headers={"Authorization": f"Bearer {tokens['access_token']}"},
    params={"per_page": 100, "page": 1},
    timeout=30,
)
response.raise_for_status()
activities = response.json()

os.makedirs("data/raw", exist_ok=True)
with open("data/raw/activities.json", "w", encoding="utf-8") as f:
    json.dump(activities, f, indent=2)
print(f"Saved {len(activities)} activities")
