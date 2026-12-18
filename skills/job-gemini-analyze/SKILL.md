---
name: job-gemini-analyze
description: >-
  Uses Gemini AI to score a job posting against the user's profile and
  highlight skill gaps, strengths, and red flags. Use for "analyze this job",
  "how good a fit am I for...", "score this posting", or any URL/JD the user
  pastes.
---

# Analyze a job posting with Gemini

## What you need

- `~/.claude/job-search/profile.md` — the user's profile (from `/job-profile`)
- A job description: URL, pasted text, or company + role name

## Steps

1. If the user gave a URL, fetch the page text with `curl -s URL | python3 -c "import sys,html,re; t=sys.stdin.read(); t=re.sub('<[^>]+>','',t); print(html.unescape(t)[:6000])"`.
   If they pasted text, use it directly.
2. Read `~/.claude/job-search/profile.md`.
3. Run the analyzer:

```bash
python3 ~/.claude/skills/job-gemini-analyze/analyze.py \
  --jd "JOB_DESCRIPTION_TEXT" \
  --profile "$(cat ~/.claude/job-search/profile.md)"
```

4. Present the JSON output as a formatted report:
   - **Fit score** (0-100) with a one-line verdict
   - **Strengths** — what the user has that the role wants
   - **Gaps** — skills/experience missing
   - **Red flags** — anything concerning in the posting
   - **Recommendation** — apply / skip / negotiate scope

After showing the report, offer to run `/job-gemini-resume` to tailor the resume.
