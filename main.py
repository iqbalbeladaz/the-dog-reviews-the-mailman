#!/usr/bin/env python3
"""The Dog Reviews the Mailman — make.fun bounty entry.

Writes one funny one-line review a dog gives the mailman to
/output/entry.txt. Gate: 1-200 characters, one line, not only whitespace.
"""

import os

ENTRY = (
    "One star. He knocks, I bark, he leaves — same show every day, "
    "and he has never once delivered a single treat. "
    "I have filed 312 complaints through the letterbox."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, f"entry is {len(ENTRY)} chars, gate is 1-200"
    assert "\n" not in ENTRY.strip(), "entry must be one line"
    assert ENTRY.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
