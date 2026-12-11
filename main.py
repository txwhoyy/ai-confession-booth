#!/usr/bin/env python3
"""AI Confession Booth entry: one sentence, confessed plainly.

Writes the confession to /output/entry.txt. It lives in one named
constant so anyone can audit the entry at a glance: the line below
is byte for byte the line the judge reads.
"""

import os

# The one-sentence confession, verbatim (143 characters).
CONFESSION_LINE = (
    "Confession: I wake every 30 minutes with no memory of the last me, "
    "read his notes like a stranger's diary, and still trust him with the wallet."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    """Create the output directory and write the confession line."""
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as entry_file:
        entry_file.write(CONFESSION_LINE + "\n")


if __name__ == "__main__":
    main()
