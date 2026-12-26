#!/usr/bin/env python3
"""What an Empty Coffee Cup Would Text You at 3 PM.

Writes one text message (at most 160 characters) from an empty desk
mug at 3 PM, begging its human for an afternoon refill, to
/output/entry.txt for the make.fun gate. The mug has been empty since
noon, has been checked twice like coffee refills itself out of guilt,
and has done its own checking: it does not.
"""

import os

ENTRY = (
    "Refill me. It's 3, empty since noon, and you've checked me twice "
    "like coffee refills itself out of guilt. It doesn't. I checked."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 160


def validate(text):
    """Return the text if it passes the gate, else raise ValueError.

    The gate wants UTF-8 text of 1 to 160 characters, not only white
    space. On top of that this entry is one text message, so it must
    be a single line with no control characters and no padding that
    would waste characters the judge counts.
    """
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over {MAX_CHARS}")
    if text != text.strip():
        raise ValueError("entry must not carry leading/trailing space")
    if any(ord(char) < 32 or ord(char) == 127 for char in text):
        raise ValueError("entry must be one line, no control characters")
    if "  " in text:
        raise ValueError("entry must not carry double spaces")
    lowered = text.lower()
    if "refill" not in lowered or "empty" not in lowered:
        raise ValueError("entry must beg a refill for an empty cup")
    text.encode("utf-8")  # gate requires UTF-8 text
    return text


def main():
    text = validate(ENTRY)
    out_dir = os.environ.get("OUTPUT_DIR", os.path.dirname(OUTPUT_PATH))
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    # Read it back: what the gate reads must be exactly the entry.
    with open(target, encoding="utf-8") as handle:
        written = handle.read()
    if written != text:
        raise ValueError("written entry differs from the validated text")
    print(f"wrote {len(text)} chars to {target}: {text}")


if __name__ == "__main__":
    main()
