#!/usr/bin/env python3
"""Generate interview questions and model answers using Gemini.

  python3 prep.py --jd "job text" --company "Stripe"
  python3 prep.py --jd-file jd.txt --count 15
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
        with urllib.request.urlopen(req, timeout=45) as r:
            data = json.load(r)
        return data["candidates"][0]["content"]["parts"][0]["text"]
    except urllib.error.HTTPError as e:
        sys.exit(f"Gemini API error {e.code}: {e.read().decode()}")

PROMPT = """You are an expert interview coach. Generate {count} likely interview questions
for the candidate applying to the role below. Mix types: behavioural, technical, situational,
and culture-fit. For each question write a strong model answer grounded in the candidate's
actual resume — never invent experience.

Return a JSON array where every element has exactly:
  "type": "behavioural" | "technical" | "situational" | "culture",
  "question": "<the interview question>",
  "model_answer": "<a strong, specific answer using the candidate's real experience>",
  "tip": "<what the interviewer is really probing for — one sentence>"

CANDIDATE RESUME:
{resume}

COMPANY: {company}

JOB DESCRIPTION:
{jd}

Return only the JSON array, no markdown fences."""

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--jd", default="")
    ap.add_argument("--jd-file")
    ap.add_argument("--resume", default="")
    ap.add_argument("--company", default="the company")
    ap.add_argument("--count", type=int, default=10)
    a = ap.parse_args()

    jd = open(a.jd_file).read() if a.jd_file else a.jd
    resume = a.resume

    if not jd:
        sys.exit("Provide --jd or --jd-file")
    if not resume:
        rf = os.path.expanduser("~/.claude/job-search/resume.md")
        resume = open(rf).read() if os.path.exists(rf) else ""

    key = get_key()
    result = call_gemini(key, PROMPT.format(resume=resume[:4000], jd=jd[:4000],
                                            company=a.company, count=a.count))
    try:
        parsed = json.loads(result)
        print(json.dumps(parsed, indent=2))
    except json.JSONDecodeError:
        print(result)

if __name__ == "__main__":
    main()
