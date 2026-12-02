"""Last Words at One Percent.

Writes a phone battery's last words at 1% to
``$MAKEFUN_OUTPUT_DIR/entry.txt`` (default ``/output``).

The sentence is a fixed, hand-written line: deterministic, no network,
no randomness, no clock. It is validated against the competition gate
before it is written: UTF-8 text, 1-200 characters, a single line, no
leading or trailing whitespace, and no control characters (a stray
control character could garble how a judge reads the entry).
"""

import os
import sys

# The entry: a phone battery's last words at 1%, spoken to its owner.
SENTENCE = (
    "I held on through the group chat, the maps, and your 2 a.m. "
    "doomscroll — and you let me die next to a charger. A CHARGER."
)

MAX_CHARS = 200


def validate(text: str) -> None:
    """Check the sentence against the competition gate.

    Raises ValueError with a clear message on the first failure.
    """
    if not text:
        raise ValueError("entry is empty")
    if not text.strip():
        raise ValueError("entry is only whitespace")
    if text != text.strip():
        raise ValueError("entry has leading or trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if any(ord(ch) < 32 and ch not in "\n\r\t" for ch in text):
        raise ValueError("entry contains control characters")
    if len(text) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(text)} characters, over the {MAX_CHARS} limit"
        )


def main() -> None:
    validate(SENTENCE)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        # One line plus a trailing newline: still a single line of text,
        # and the total stays well inside the 200-character gate.
        handle.write(SENTENCE + "\n")


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError) as error:
        print(f"error: {error}", file=sys.stderr)
        raise SystemExit(1)
