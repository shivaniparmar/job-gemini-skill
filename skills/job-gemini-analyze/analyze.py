#!/usr/bin/env python3
"""Score a job posting against the user's profile using Gemini.

  python3 analyze.py --jd "job description text" --profile "profile text"
  python3 analyze.py --jd-file jd.txt --profile-file profile.md
"""
import argparse, json, os, sys, urllib.request, urllib.error

KEY_FILE = os.path.expanduser("~/.claude/job-search/gemini_key.txt")
MODEL = "gemini-2.0-flash"

def get_key():
    k = os.environ.get("GEMINI_API_KEY", "")
    if k:
        return k
    if os.path.exists(KEY_FILE):
        return open(KEY_FILE).read().strip()
    sys.exit("No Gemini API key. Run /job-gemini-setup first.")

def call_gemini(key, prompt):
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:generateContent?key={key}"
    body = json.dumps({"contents": [{"parts": [{"text": prompt}]}],
                       "generationConfig": {"responseMimeType": "application/json"}}).encode()
    req = urllib.request.Request(url, body, {"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            data = json.load(r)
        return data["candidates"][0]["content"]["parts"][0]["text"]
    except urllib.error.HTTPError as e:
        sys.exit(f"Gemini API error {e.code}: {e.read().decode()}")

PROMPT = """You are an expert job-fit analyst. Given a candidate profile and a job description,
return a JSON object with exactly these keys:

{{
  "fit_score": <integer 0-100>,
  "verdict": "<one sentence>",
  "strengths": ["<item>", ...],
  "gaps": ["<item>", ...],
  "red_flags": ["<item>", ...],
  "recommendation": "apply" | "skip" | "negotiate scope",
  "recommendation_reason": "<one sentence>"
}}

CANDIDATE PROFILE:
{profile}

JOB DESCRIPTION:
{jd}

Return only the JSON object, no markdown fences."""

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--jd", default="")
    ap.add_argument("--jd-file")
    ap.add_argument("--profile", default="")
    ap.add_argument("--profile-file")
    a = ap.parse_args()

    jd = open(a.jd_file).read() if a.jd_file else a.jd
    profile = open(a.profile_file).read() if a.profile_file else a.profile

    if not jd:
        sys.exit("Provide --jd or --jd-file")
    if not profile:
        pf = os.path.expanduser("~/.claude/job-search/profile.md")
        if os.path.exists(pf):
            profile = open(pf).read()
        else:
            sys.exit("No profile found. Run /job-profile first.")

    key = get_key()
    result = call_gemini(key, PROMPT.format(profile=profile[:3000], jd=jd[:4000]))
    try:
        parsed = json.loads(result)
        print(json.dumps(parsed, indent=2))
    except json.JSONDecodeError:
        print(result)

if __name__ == "__main__":
    main()
