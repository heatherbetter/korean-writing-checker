# korean-writing-checker

Pre-publish checks for my Korean blog drafts. Repetition is what makes
a draft read as AI-written, so the checker focuses on rhythm, not just
typos:

- body length (1,500+ characters, spaces and markers excluded)
- the same sentence ending 3 or more times in a row
- banned expressions from my style list
- commas/periods left in the body (my posts separate sentences with
  line breaks instead)

```bash
python check_endings.py draft.md
```

Standard library only. Part of the HeatherBetter writing workflow —
https://blog.naver.com/heatherbetter
