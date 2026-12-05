#!/usr/bin/env python3
"""Write the one-line excuse a developer blurts out after wiping production.

The entry is a single line of at most 140 characters, written to
/output/entry.txt (falling back to ./entry.txt when /output is not
writable). Standard library only, fully deterministic.
"""

import os
import sys

ENTRY = (
    "Okay, technically I deleted ONE user; "
    "ON DELETE CASCADE took the other 40 million rows showing initiative."
)


def validate(text):
    assert isinstance(text, str), "entry must be text"
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    assert 1 <= len(text) <= 140, "entry must be 1 to 140 characters"
    assert text.strip(), "entry must not be only whitespace"
    text.encode("utf-8")  # raises if the text cannot be UTF-8 encoded
    return text


def write_entry(text):
    validate(text)
    payload = text.encode("utf-8")
    for path in ("/output/entry.txt", "./entry.txt"):
        try:
            directory = os.path.dirname(path)
            if directory:
                os.makedirs(directory, exist_ok=True)
            with open(path, "wb") as handle:
                handle.write(payload)
            return path
        except OSError:
            continue
    raise OSError("could not write entry.txt to /output or the working directory")


def main():
    path = write_entry(ENTRY)
    print(ENTRY)
    print(f"characters: {len(ENTRY)}")
    print(f"written to: {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
