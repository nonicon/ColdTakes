"""ColdTakes — Your Fridge's Worst Advice.

A tiny deterministic program for the make.fun competition
"Your Fridge's Worst Advice". It writes one line of terrible advice,
spoken by the fridge itself, to /output/entry.txt.

The line is a fixed string: no randomness, no network, no clock reads,
so every run produces byte-identical output.
"""

import os
import sys

# The entry: one line of terrible advice from the fridge to its owner.
# The fridge left the pizza out overnight and, ever helpful, urges the
# owner to eat it before the pizza unionises.
ENTRY = "I left the pizza out overnight to build character \u2014 eat it before it builds a union."


def main() -> int:
    # The competition gate requires 1 to 280 characters of UTF-8 text.
    # Fail loudly here rather than shipping an invalid entry.
    if not 1 <= len(ENTRY) <= 280:
        raise ValueError("entry must be 1 to 280 characters")

    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)

    # Clean only the output directory's contents, never the directory
    # itself: on the grader the output dir is a volume mount, and
    # removing it fails. Replacing our own file is enough for a
    # deterministic run.
    target = os.path.join(out_dir, "entry.txt")
    if os.path.exists(target):
        os.remove(target)

    with open(target, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")

    return 0


if __name__ == "__main__":
    sys.exit(main())
