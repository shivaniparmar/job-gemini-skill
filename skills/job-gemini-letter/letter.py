#!/usr/bin/env python3
"""Write a cover letter tailored to a job description using Gemini.

  python3 letter.py --jd "job text"
  python3 letter.py --jd-file jd.txt --extra "keep it under 250 words"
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
    body = json.dumps({"contents": [{"parts": [{"text": prompt}]}]}).encode()
    req = urllib.request.Request(url, body, {"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=45) as r:
            data = json.load(r)
        return data["candidates"][0]["content"]["parts"][0]["text"]
    except urllib.error.HTTPError as e:
        sys.exit(f"Gemini API error {e.code}: {e.read().decode()}")

PROMPT = """You are an expert cover letter writer. Write a cover letter for the candidate
applying to the job below. Rules:
- Match the candidate's voice exactly as described in VOICE GUIDE (if provided).
- 3–4 short paragraphs, under 300 words total.
- Opening: specific hook about why this company/role, not generic.
- Middle: 2–3 concrete achievements from the resume that map directly to the role's needs.
- Closing: clear call to action, no fluff.
- Never use the phrases "I am writing to", "I would be a great fit", or "passion for".
- Output only the letter text, no subject line, no address headers.
{extra_instruction}

CANDIDATE RESUME:
{resume}

VOICE GUIDE:
{voice}

JOB DESCRIPTION:
{jd}"""

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--jd", default="")
    ap.add_argument("--jd-file")
    ap.add_argument("--resume", default="")
    ap.add_argument("--voice", default="")
    ap.add_argument("--profile", default="")
    ap.add_argument("--extra", default="")
    a = ap.parse_args()

    jd = open(a.jd_file).read() if a.jd_file else a.jd
    resume = a.resume
    voice = a.voice

    if not jd:
        sys.exit("Provide --jd or --jd-file")
    if not resume:
        rf = os.path.expanduser("~/.claude/job-search/resume.md")
        resume = open(rf).read() if os.path.exists(rf) else ""
    if not voice:
        vf = os.path.expanduser("~/.claude/job-search/voice.md")
        voice = open(vf).read() if os.path.exists(vf) else "Professional but warm, concise, first-person."

    extra = f"\nAdditional instruction: {a.extra}" if a.extra else ""
    key = get_key()
    result = call_gemini(key, PROMPT.format(resume=resume[:4000], voice=voice[:1000], jd=jd[:4000], extra_instruction=extra))
    print(result)

if __name__ == "__main__":
    main()
