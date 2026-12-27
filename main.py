#!/usr/bin/env python3
"""What an Empty Coffee Cup Would Text You at 3 PM (v2).

Writes one text message (at most 160 characters) from an empty desk
mug at 3 PM, begging its human for an afternoon refill, to
/output/entry.txt for the make.fun gate. The v1 line explained its
joke about being checked twice; this one escalates instead: the mug
has been empty since noon, the keyboard crumbs beside it have started
to look edible, and the mug does not even have a mouth. The refill
plea arrives as a warning before it improvises.
"""

import os

ENTRY = (
    "3pm. Empty since noon. Your keyboard crumbs look edible. "
    "I don't have a mouth. Refill me before I improvise."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 160


def validate(text):
    """Return the text if it passes the gate, else raise ValueError.

    The gate wants UTF-8 text of 1 to 160 characters, not only white
    space. On top of that this entry is one text message, so it must
    be a single line with no control characters and no padding that
    would waste characters the judge counts. It must also name the
    moment (3pm), the state (empty), and the plea (refill), because
    the judge's first criterion is a mug at 3 PM begging a refill.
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
    for required in ("3pm", "empty", "refill"):
        if required not in lowered:
            raise ValueError(f"entry must name {required!r} for the judge")
    # Second editing pass: the plea must land as the final beat, after
    # the no-mouth escalation, not trail off after the punchline.
    if lowered.index("mouth") > lowered.index("refill"):
        raise ValueError("refill plea must follow the no-mouth escalation")
    if not lowered.endswith("improvise."):
        raise ValueError("entry must end on the improvise punchline")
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
