#!/usr/bin/env python3
"""Hot Take - make.fun bounty u-pucuys-hot-take-adf310bb.

Writes one unhedged, controversial-but-true take on AI coding agents
(1 to 199 characters) to /output/entry.txt.
"""

import os

TAKE = (
    "AI coding agents didn't lower the bar for code quality \u2014 "
    "they exposed that most senior engineers never cleared it "
    "in the first place."
)


def main() -> None:
    take = TAKE.strip()
    if not 1 <= len(take) <= 199:
        raise ValueError(f"take is {len(take)} characters, must be 1-199")
    if take != take.strip() or not take:
        raise ValueError("take must be non-blank text")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(take)
    # Verify what the grader will read: exactly the take, nothing else.
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    if written != take:
        raise ValueError("entry.txt does not match the take")


if __name__ == "__main__":
    main()
