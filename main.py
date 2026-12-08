#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest.

Writes one sentence — our best idea for more badge mints and more daily
check-ins — to /output/entry.txt.
"""

import os

SENTENCE = (
    "Show each holder's current streak beside the next auto-minted soulbound "
    "badge milestone at 3, 7, 14, or 30 days, giving daily check-ins a visible "
    "goal that encourages return visits."
)


def main():
    # Gate self-check: the entry must be UTF-8, 1-240 chars, one sentence.
    assert 1 <= len(SENTENCE) <= 240, "sentence outside 1-240 char gate"
    assert SENTENCE.count(".") == 1 and SENTENCE.endswith("."), "must be one sentence"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
