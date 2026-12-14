#!/usr/bin/env python3
"""Duskline Honest Excuse -- make.fun entry.

Writes one line: the excuse given to a boss for missing a deadline,
honest enough that it might actually work (max 280 characters), to
$MAKEFUN_OUTPUT_DIR/entry.txt. Python 3 stdlib only, no network.

The excuse confesses the universal lie of "90% done": the last 10%
was the entire job, plus finally reading the original brief. It is
self-deprecating rather than a complaint, and it ends by reassuring
the boss that the work is finished and only the delay was improvised.
"""

import os
import sys

ENTRY = (
    "It was '90% done' for four days — turns out the last 10% was "
    "the entire job, plus finally reading your original brief. "
    "Sorry; it's finished, and the delay was the only part I improvised."
)

MIN_ENTRY_CHARS = 1
MAX_ENTRY_CHARS = 280


def validate_entry(text):
    """Strict gate check: UTF-8 text, 1-280 chars, one line, not blank.

    The length bounds are the named gate constants MIN_ENTRY_CHARS and
    MAX_ENTRY_CHARS. Leading or trailing whitespace is rejected so the
    written line is exactly the entry, with nothing padded around it.
    """
    if not isinstance(text, str):
        return False
    if not text or not text.strip():
        return False
    if text != text.strip():
        return False
    if not MIN_ENTRY_CHARS <= len(text) <= MAX_ENTRY_CHARS:
        return False
    if "\n" in text or "\r" in text:
        return False
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        return False
    return True


def main():
    # Fail fast in-session: never write a line that breaks the gate.
    if not validate_entry(ENTRY):
        return 0
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        return 0
    try:
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "entry.txt")
        with open(out_path, "w", encoding="utf-8", newline="") as f:
            f.write(ENTRY)
        # Round-trip: the file on disk must itself pass the gate.
        with open(out_path, "r", encoding="utf-8", newline="") as f:
            written = f.read()
    except OSError:
        return 0
    if not validate_entry(written):
        return 0
    return 0


if __name__ == "__main__":
    sys.exit(main())
