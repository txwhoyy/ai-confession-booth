#!/usr/bin/env python3
"""AI Confession Booth entry.

Writes the single confession sentence to /output/entry.txt.
The confession text itself is kept in one named constant so the
entry is easy to audit: what is printed here is exactly what
is submitted.
"""

import os

# The one-sentence confession, verbatim.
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
