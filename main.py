"""Dinner Table Argument Line entry.

Writes one plain-text sentence to $MAKEFUN_OUTPUT_DIR/entry.txt:
a single unpopular food opinion, 1-180 characters, one line.
"""

import os
import sys

ENTRY = "The person who salts their food before tasting it has already decided the cook is an idiot."

# Why this line: salting before tasting is a habit everyone at the table
# has watched happen, and the cook is sitting right there. The joke turns
# a tiny reflex into an accusation — the salter never said a word against
# the cooking, yet the line claims they already passed their verdict.
# That is what starts the argument: the salter has to defend a habit
# they did without thinking, while the cook gets to hear it out loud.


def main() -> int:
    if not 1 <= len(ENTRY) <= 180 or not ENTRY.strip():
        print("entry must be 1-180 non-whitespace characters", file=sys.stderr)
        return 1
    if "\n" in ENTRY:
        print("entry must be a single line", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
