---
name: job-gemini-prep
description: >-
  Uses Gemini AI to generate likely interview questions for a role and write
  model answers grounded in the user's real experience. Use for "prep me for
  my interview at...", "what will they ask?", "generate interview questions
  for this job", or before a scheduled interview.
---

# Interview prep with Gemini

## What you need

- `~/.claude/job-search/profile.md` — user's profile
- `~/.claude/job-search/resume.md` — master resume
- A job description and optionally the company name

## Steps

1. Fetch or receive the job description.
2. Run:

```bash
python3 ~/.claude/skills/job-gemini-prep/prep.py \
  --jd "JOB_DESCRIPTION_TEXT" \
  --resume "$(cat ~/.claude/job-search/resume.md)" \
  --company "COMPANY_NAME"
```

3. The script returns a JSON list of questions, each with:
   - `type` — behavioural / technical / culture / situational
   - `question` — the interview question
   - `model_answer` — a strong answer grounded in the user's resume
   - `tip` — one coaching note (what interviewers are really probing)

4. Present the Q&A as a clean numbered list grouped by type.
5. Offer to run `/job-mock` for a live mock interview using these questions.
