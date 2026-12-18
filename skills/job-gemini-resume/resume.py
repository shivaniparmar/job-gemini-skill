#!/usr/bin/env python3
"""Tailor a resume to a job description using Gemini.

  python3 resume.py --jd "job text" --resume "resume text"
  python3 resume.py --jd-file jd.txt --extra "emphasise leadership more"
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

PROMPT = """You are an expert resume writer. Tailor the candidate's master resume
for the job description below. Rules:
- NEVER invent experience, employers, titles, or credentials — only restructure and rephrase.
- Mirror the job's language and keywords where it's truthful to do so.
- Reorder bullet points so the most relevant ones appear first.
- Remove or shrink experience clearly irrelevant to this role.
- Keep the same Markdown structure as the original.
- Output only the tailored resume in Markdown, no preamble or commentary.
{extra_instruction}

MASTER RESUME:
{resume}

JOB DESCRIPTION:
{jd}"""

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--jd", default="")
    ap.add_argument("--jd-file")
    ap.add_argument("--resume", default="")
    ap.add_argument("--resume-file")
    ap.add_argument("--profile", default="")
    ap.add_argument("--extra", default="", help="extra instructions for this run")
    a = ap.parse_args()

    jd = open(a.jd_file).read() if a.jd_file else a.jd
    resume = open(a.resume_file).read() if a.resume_file else a.resume

    if not jd:
        sys.exit("Provide --jd or --jd-file")
    if not resume:
        rf = os.path.expanduser("~/.claude/job-search/resume.md")
        if os.path.exists(rf):
            resume = open(rf).read()
        else:
            sys.exit("No resume found. Run /job-profile first.")

    extra = f"\nAdditional instruction: {a.extra}" if a.extra else ""
    key = get_key()
    result = call_gemini(key, PROMPT.format(resume=resume[:5000], jd=jd[:4000], extra_instruction=extra))
    print(result)

if __name__ == "__main__":
    main()
