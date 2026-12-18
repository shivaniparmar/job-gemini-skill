#!/usr/bin/env python3
"""Quick key verification — prints OK or an error message."""
import json, os, sys, urllib.request, urllib.error

KEY_FILE = os.path.expanduser("~/.claude/job-search/gemini_key.txt")

def get_key():
    k = os.environ.get("GEMINI_API_KEY", "")
    if k:
        return k
    if os.path.exists(KEY_FILE):
        return open(KEY_FILE).read().strip()
    sys.exit("No key found. Run /job-gemini-setup first.")

key = get_key()
url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.0-flash:generateContent?key={key}"
body = json.dumps({"contents": [{"parts": [{"text": "Reply with the single word OK."}]}]}).encode()
try:
    req = urllib.request.Request(url, body, {"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=15) as r:
        data = json.load(r)
    text = data["candidates"][0]["content"]["parts"][0]["text"].strip()
    print("OK" if "ok" in text.lower() else text)
except urllib.error.HTTPError as e:
    print(f"API error {e.code}: {e.read().decode()}", file=sys.stderr)
    sys.exit(1)
