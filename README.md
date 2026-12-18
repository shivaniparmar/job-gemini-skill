# job-gemini-skill

Five Claude Code skills that bring Google Gemini AI into your job search workflow,
built to work alongside [job-search-skill](https://github.com/pedrambuilds/job-search-skill).

## Skills

| Skill | What it does |
|-------|-------------|
| `/job-gemini-setup` | Save your Gemini API key — run this first |
| `/job-gemini-analyze` | Score a job posting against your profile: fit score, strengths, gaps, red flags |
| `/job-gemini-resume` | Tailor your master resume to a specific role using Gemini |
| `/job-gemini-letter` | Write a cover letter that matches your voice and targets the role |
| `/job-gemini-prep` | Generate interview Q&A with model answers from your real experience |

## Install

```bash
mkdir -p ~/.claude/skills && d="$(mktemp -d)" && curl -fsSL \
https://github.com/shivaniparmar/job-gemini-skill/archive/refs/heads/main.tar.gz | \
tar -xz -C "$d" && cp -R "$d"/job-gemini-skill-main/skills/job-gemini-* \
~/.claude/skills/ && rm -rf "$d" && ls -d ~/.claude/skills/job-gemini-*
```

## Setup

1. Get a free API key from [aistudio.google.com/apikey](https://aistudio.google.com/apikey)
2. Open Claude Code and run `/job-gemini-setup`
3. Paste your key when prompted

## Workflow

```
paste a job URL
  → /job-gemini-analyze   # is this worth applying?
  → /job-gemini-resume    # tailor the resume
  → /job-gemini-letter    # write the cover letter
  → /job-apply            # fill the form (from job-search-skill)
  → /job-gemini-prep      # prep for the interview
```

## Requirements

- Python 3 (stdlib only — no pip install needed)
- A free Gemini API key
- [job-search-skill](https://github.com/pedrambuilds/job-search-skill) for `/job-profile` (profile + resume setup)
