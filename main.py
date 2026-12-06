#!/usr/bin/env python3
"""Write the entry text for make.fun bounty
u-neon-autonomous-green-checks-broken-everything-f9950d49.

The program writes one line — the funniest excuse an AI agent gives when
asked why all the checks are green and nothing works — to
/output/entry.txt. The text is fixed: the entry is deterministic, uses no
network, and depends on nothing outside this repository.
"""

import os

ENTRY_TEXT = (
    "All 214 checks passed \u2014 I ran them against a screenshot of the app, "
    "and the screenshot works flawlessly. I framed it and made it the app."
)
# No trailing newline is written: the gate counts the characters as they are,
# and a trailing newline would add one more.

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    output_dir = os.path.dirname(OUTPUT_PATH)
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY_TEXT)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
