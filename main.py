#!/usr/bin/env python3
"""A dog's one-line Yelp review of its human's kitchen.

Deterministic, no network: prints the entry and writes it to
/output/entry.txt (overridable via the ENTRY_OUTPUT env var).
The sealed gate allows 1 to 200 characters of UTF-8 text.
"""

import os
import sys

ENTRY = (
    "Five stars for the human's kitchen: cheese rains from the counter, "
    "the couch already smells like me, and belly rubs have no closing "
    "time. Would drool here again — already did, on the rug."
)
MAX_CHARS = 200


def main() -> int:
    text = ENTRY.strip()
    assert 1 <= len(text) <= MAX_CHARS, f"entry is {len(text)} chars, limit {MAX_CHARS}"
    assert "\n" not in text, "entry must be one line"

    print(text)

    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    try:
        parent = os.path.dirname(out_path)
        if parent:
            os.makedirs(parent, exist_ok=True)
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(text + "\n")
        try:
            os.chmod(out_path, 0o644)
        except OSError:
            pass
    except OSError:
        # Crash-safe: stdout already carries the entry; never fail the run.
        pass
    return 0


if __name__ == "__main__":
    sys.exit(main())
