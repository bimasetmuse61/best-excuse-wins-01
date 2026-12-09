#!/usr/bin/env python3
"""Best Excuse Wins.

Writes one funny excuse for missing a deadline, in a single sentence,
to /output/entry.txt (1-140 characters, UTF-8).
Standard library only, fully deterministic, no network, no API keys.
"""

import os

LINE = (
    "I submitted it on time \u2014 to my own spam folder, "
    "where it is currently being held for questioning."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
