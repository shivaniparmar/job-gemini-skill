---
name: job-gemini-resume
description: >-
  Uses Gemini AI to tailor the user's master resume to a specific job posting —
  reorders bullet points, surfaces the most relevant experience, and mirrors
  the job's language without inventing anything. Use for "tailor my resume for
  this role", "rewrite my resume for...", or after /job-gemini-analyze.
---

# Tailor your resume with Gemini

## What you need

- `~/.claude/job-search/resume.md` — master resume (from `/job-profile`)
- `~/.claude/job-search/profile.md` — user profile
- A job description: URL or pasted text

## Steps

1. Fetch or receive the job description (same as `/job-gemini-analyze` step 1).
2. Run:

```bash
python3 ~/.claude/skills/job-gemini-resume/resume.py \
  --jd "JOB_DESCRIPTION_TEXT" \
  --resume "$(cat ~/.claude/job-search/resume.md)" \
  --profile "$(cat ~/.claude/job-search/profile.md)"
```

3. The script returns a tailored resume in Markdown.
4. Show it to the user. Ask if they want to:
   - **Save it** → write to `~/.claude/job-search/resume-tailored.md`
   - **Adjust it** → take their feedback and re-run with extra instructions via `--extra`
   - **Use it** → move on to `/job-gemini-letter`

Never invent experience, credentials, or employers. Only restructure and rephrase what exists.
