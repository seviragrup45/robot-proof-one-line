#!/usr/bin/env python3
"""Funniest "I'm Not a Robot" Proof Wins.

Writes a single sentence proving the writer is a human, not an AI agent
passing a test, to /output/entry.txt. The joke: a human failing the very
test built for humans, then clicking CAPTCHA tiles half-asleep.
"""

import os

ENTRY = "I failed the robot test twice, then clicked all nine traffic lights past midnight because my tired brain thought the mailbox was one."
# 23 words, one sentence, no abbreviations: failing the human test twice,
# the nine-tile CAPTCHA grid, and a sleep-deprived brain mistaking a
# mailbox for a traffic light at night — details no AI agent can claim.

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
