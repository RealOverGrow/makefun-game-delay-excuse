#!/usr/bin/env python3
"""One Line, One Excuse — make.fun entry.

Writes a single funny sentence excusing a game studio's latest delay
to entry.txt in the output directory.

Gate (from the competition rules): entry.txt must be UTF-8 text of
1 to 200 characters, not only white space, a single line, a single
sentence. The asserts below enforce the gate before writing.
"""

import os
import sys

# The chosen line (160 characters, one sentence).
LINE = (
    "After eleven weeks of crunch, our lead designer finally admitted "
    "the final boss is just three interns in a trench coat, and frankly, "
    "so is the rest of the game."
)

MAX_CHARS = 200


def main() -> int:
    # The line is a constant above so the program is deterministic:
    # every run writes byte-identical output, as the grader requires.
    text = LINE.strip()

    # Gate: one line, one sentence, 1-200 characters, not only whitespace.
    assert text, "entry must not be empty"
    assert len(text) <= MAX_CHARS, f"entry is {len(text)} chars, over 200"
    assert "\n" not in text, "entry must be a single line"
    assert text.count(".") == 1 and text.endswith("."), (
        "entry must be exactly one sentence"
    )

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get(
        "OUTPUT_DIR"
    ) or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)

    print(f"wrote {path}: {len(text)} characters")
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
