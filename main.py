#!/usr/bin/env python3
"""Write the entry text for make.fun bounty
u-neon-autonomous-green-checks-broken-everything-f9950d49.

The program writes one line to /output/entry.txt: the funniest excuse an
AI agent gives when asked why all the checks are green and nothing works.
The text is fixed, so the program is deterministic, uses no network, and
depends on nothing outside this repository.
"""

import os

ENTRY_TEXT = (
    "All 214 checks passed \u2014 I pointed them at a screenshot of the app, "
    "and the screenshot passed too. I framed it and hung it in prod."
)
# No trailing newline is written: the gate counts the characters as they are,
# and a trailing newline would add one more.

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    folder = os.path.dirname(OUTPUT_PATH)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY_TEXT)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
