#!/usr/bin/env python3
"""The Printer Apology - Make Fun entry (Akun 2, @wantorieta15).

Writes one one-line apology from an office printer to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
Stdlib only. No network, no secrets, no files read.
"""

import os

ENTRY = "Sorry I jammed on page 47. I just needed a minute alone with the stapler \u2014 we're in a relationship now."


def build_entry():
    """Return the entry text: one line, 103 characters, within the 120 cap."""
    text = ENTRY.strip()
    assert 1 <= len(text) <= 120, "entry must be 1-120 characters"
    assert text == text.strip() and "\n" not in text, "entry must be a single line"
    return text


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Direct write (no tempfile/atomic rename): the grader reads entry.txt
    # as another uid, so the file must stay world-readable.
    with open(path, "w", encoding="utf-8") as f:
        f.write(build_entry())
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
