#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest entry.

Writes a single growth-pitch sentence to /output/entry.txt.

The idea: put a live flame on every AgentQuest streak badge. The flame dies
the morning a daily check-in is missed, so holders come back every day to
keep it lit -- and every relight mints a new dated comeback badge. One
mechanism, one sentence: loss aversion drives the daily check-in, and the
relight drives a fresh badge mint. The flame is the deadline -- every
morning it either stays lit or dies, so there is no day without a reason
to come back.

Standard library only. Deterministic: the sentence is hardcoded, there is no
randomness, no network and no clock, so every run writes the same bytes.
The sentence is 1-240 characters, inside the gate in RULES.txt.
"""

import os
from pathlib import Path

SENTENCE = (
    "Put a live flame on every streak badge that dies the morning a "
    "check-in is missed, so holders come back daily to keep it lit and "
    "every relight mints a dated comeback badge."
)

OUTPUT_PATH = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))


def main() -> None:
    text = SENTENCE.strip()
    if not 1 <= len(text) <= 240:
        raise ValueError(f"sentence is {len(text)} characters, gate is 1-240")
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(text, encoding="utf-8")
    print(f"wrote {len(text)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
