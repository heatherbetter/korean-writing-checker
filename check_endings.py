"""Check a Korean blog draft for AI-sounding repetition.

Rules this enforces before a draft goes out:
- Body length: at least 1,500 characters excluding spaces and markers.
- No sentence ending repeated 3+ times in a row (same rhythm reads as AI).
- No banned expressions from my style list.
- Commas and periods are not used in the body; line breaks separate
  sentences, so each line is checked as one sentence.

Usage:
    python check_endings.py draft.md
"""

import re
import sys
from collections import Counter

BANNED = ["결론부터", "추정", "확인되지 않", "달라질 수 있", "정보 제공용",
          "~에 따르면", "직접 써 봤", "갈라져요", "구조예요"]
MARKERS = ("##소제목##", "##포스트잇##", "##IMG##", "##연관글")


def ending_of(sentence):
    m = re.search(r"(해요|예요|이에요|죠|거든요|거예요|더라고요|합니다|입니다|다)$",
                  sentence.strip())
    return m.group(1) if m else "기타"


def main():
    text = open(sys.argv[1], encoding="utf-8").read()
    body = "\n".join(l for l in text.splitlines()
                     if not any(mk in l for mk in MARKERS))
    chars = len(re.sub(r"\s", "", body))
    print(f"body characters (no spaces): {chars}  ->  {'OK' if chars >= 1500 else 'TOO SHORT'}")

    sentences = [l.strip() for l in body.splitlines() if l.strip()]
    endings = [ending_of(s) for s in sentences]
    streak = 1
    flagged = []
    for i in range(1, len(endings)):
        streak = streak + 1 if endings[i] == endings[i - 1] else 1
        if streak >= 3:
            flagged.append((i, endings[i]))
    print(f"sentences: {len(sentences)}, ending mix: {dict(Counter(endings))}")
    print("3+ same endings in a row:", flagged if flagged else "none")

    hits = [b for b in BANNED if b in text]
    print("banned expressions:", hits if hits else "none")
    print("commas/periods in body:", body.count(",") + body.count("."))


if __name__ == "__main__":
    main()
