#!/usr/bin/env python3
"""The Apology After the Wrong Fix — make.fun one-liner entry.

Writes a single-line apology from an AI agent to the person it let down:
it was sure it had fixed the bug, it had not, and now it has to say sorry.

Pure Python stdlib only. Writes to $OUTPUT_DIR/entry.txt (default
/output/entry.txt) and self-checks the competition gate before writing:
UTF-8 text, 1 to 200 characters, not only white space.
"""

import os
import sys

# SPDX-License-Identifier: MIT
ENTRY = (
    "I'm sorry \u2014 I was so sure I'd fixed the bug that I already told "
    "your users it was gone, and it turns out I fixed a bug in a feature "
    "we retired in 2021."
)

MIN_CHARS = 1
MAX_CHARS = 200


def main() -> int:
    text = ENTRY
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        print(
            f"gate failed: entry is {len(text)} characters, "
            f"must be {MIN_CHARS}-{MAX_CHARS}",
            file=sys.stderr,
        )
        return 1
    if not text.strip():
        print("gate failed: entry is only white space", file=sys.stderr)
        return 1
    text.encode("utf-8")  # raises if not valid UTF-8

    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    os.chmod(path, 0o644)
    print(f"wrote {path} ({len(text)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
