---
name: job-gemini-setup
description: >-
  Saves the user's Gemini API key so all job-gemini-* skills can use it.
  Use for "set my Gemini key", "configure Gemini", or when another
  job-gemini-* skill reports a missing key.
---

# Set up Gemini for your job search

All job-gemini-* skills read the key from `~/.claude/job-search/gemini_key.txt`
or the env var `GEMINI_API_KEY`.

## Steps

1. Ask the user for their Gemini API key (from aistudio.google.com/apikey).
2. Write it to disk:

```bash
mkdir -p ~/.claude/job-search
echo "THEIR_KEY_HERE" > ~/.claude/job-search/gemini_key.txt
chmod 600 ~/.claude/job-search/gemini_key.txt
```

3. Verify it works:

```bash
python3 ~/.claude/skills/job-gemini-setup/verify.py
```

If the output is `OK`, confirm to the user that Gemini is ready.
If it fails, show the error and ask them to double-check the key.
