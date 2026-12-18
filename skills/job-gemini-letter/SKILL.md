---
name: job-gemini-letter
description: >-
  Uses Gemini AI to write a cover letter that matches the user's voice and
  targets the specific role. Use for "write a cover letter for...", "draft a
  letter for this job", or after /job-gemini-resume.
---

# Write a cover letter with Gemini

## What you need

- `~/.claude/job-search/profile.md` — user's target profile
- `~/.claude/job-search/voice.md` — how the user writes (from `/job-profile`)
- `~/.claude/job-search/resume.md` — master resume
- A job description: URL or pasted text

## Steps

1. Fetch or receive the job description.
2. Run:

```bash
python3 ~/.claude/skills/job-gemini-letter/letter.py \
  --jd "JOB_DESCRIPTION_TEXT" \
  --resume "$(cat ~/.claude/job-search/resume.md)" \
  --voice "$(cat ~/.claude/job-search/voice.md 2>/dev/null)" \
  --profile "$(cat ~/.claude/job-search/profile.md)"
```

3. Show the letter to the user.
4. Ask if they want to:
   - **Save it** → `~/.claude/job-search/cover-letter.md`
   - **Adjust tone or length** → re-run with `--extra "make it shorter / more formal / ..."`
   - **Use it** → move on to `/job-apply`

The letter must sound like the user. If `voice.md` exists, honour it strictly.
