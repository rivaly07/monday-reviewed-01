#!/usr/bin/env python3
"""make.fun entry: Monday, Reviewed in One Line.

Writes the entry text to <OUTPUT_DIR>/entry.txt as UTF-8, no trailing newline.
"""

import os

LINE = (
    "My Monday: nineteen unread emails from the colleague at the next desk, "
    "the newest asking if I'd seen the first one. I replied yes."
)

# The gate: /output/entry.txt must be UTF-8 text of 1 to 200 characters and
# not only white space.
MIN_LEN = 1
MAX_LEN = 200


def output_dir():
    """Output directory: OUTPUT_DIR (local runs), then the harness mount."""
    return os.environ.get("OUTPUT_DIR") or os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def build_entry(text):
    """Return the gated entry text, raising ValueError on a broken gate rule."""
    if not isinstance(text, str):
        raise ValueError("entry must be text: the gate reads UTF-8 text")
    cleaned = text.strip()
    if not cleaned:
        raise ValueError("entry is empty or only white space: the gate needs a non-space character")
    # Checked on the raw text, so a stray newline cannot be stripped away and lost.
    for bad, name in (("\n", "newline"), ("\r", "carriage return")):
        if bad in text:
            raise ValueError(f"entry contains a {name}: it must be one line")
    length = len(cleaned)
    if length < MIN_LEN:
        raise ValueError(f"entry is {length} characters, under MIN_LEN={MIN_LEN}")
    if length > MAX_LEN:
        raise ValueError(f"entry is {length} characters, over MAX_LEN={MAX_LEN}")
    return cleaned


def main():
    text = build_entry(LINE)
    data = text.encode("utf-8")
    path = os.path.join(output_dir(), "entry.txt")
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "wb") as fh:
        fh.write(data)
    print("bytes:", len(data))
    print("chars:", len(text))
    print("path:", os.path.abspath(path))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
