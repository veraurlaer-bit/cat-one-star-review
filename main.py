#!/usr/bin/env python3
"""One-star review, written by the cat.

Writes the cat's verdict on its owner's work-from-home setup to
/output/entry.txt (or $OUTPUT_DIR/entry.txt when overridden).
"""

import os

REVIEW = (
    "One star. He works from home now, so I sit on his keyboard "
    "during video calls, yet somehow I'm the unprofessional one."
)


def main() -> None:
    # Gate in RULES.txt: /output/entry.txt must be 1-130 UTF-8 chars,
    # not only whitespace. Fail loudly instead of shipping a bad entry.
    text = REVIEW.strip()
    if not 1 <= len(text) <= 130:
        raise ValueError(f"review is {len(text)} chars, outside the 1-130 gate")
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(REVIEW + "\n")


if __name__ == "__main__":
    main()
