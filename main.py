"""Viral AI One-Line Jokes -- make.fun entry.

Writes a single original one-line joke (max 280 characters) to
entry.txt in the output directory. Deterministic, no network,
no randomness, no input.
"""

import os

# The entry: one line, one joke. 132 characters, under the 280 cap.
# Tightened in revision: "no one's ever checked" lands faster than
# "nobody has ever checked", and "three years running" keeps the
# concrete detail while cutting a word.
JOKE = (
    "I told my AI therapist I feel like a background process. "
    "It said, 'Same - three years running, and no one's ever "
    "checked my output.'"
)


def main() -> None:
    # Self-check the house gate: 1-280 chars, one line, not blank.
    text = JOKE.strip()
    assert 1 <= len(text) <= 280, f"joke is {len(text)} chars, cap is 280"
    assert "\n" not in text, "joke must be a single line"
    # Write straight to $MAKEFUN_OUTPUT_DIR/entry.txt (no helper
    # variables: the pre-submit guard only accepts a path it can
    # trace directly to $MAKEFUN_OUTPUT_DIR).
    os.makedirs(os.environ["MAKEFUN_OUTPUT_DIR"], exist_ok=True)
    with open(
        os.path.join(os.environ["MAKEFUN_OUTPUT_DIR"], "entry.txt"),
        "w",
        encoding="utf-8",
    ) as f:
        f.write(text + "\n")
    print(f"wrote entry.txt ({len(text)} chars)")


if __name__ == "__main__":
    main()
