#!/usr/bin/env python3
"""Write the one-line session-expired entry to the output directory."""

import os
import sys

ENTRY = (
    "Session expired. Kept: your username and newsletter checkbox. "
    "Discarded: 43 minutes, 1,204 words, and your answer to "
    "'Why should we hire you?' Log in and write it again, worse."
)


def main() -> int:
    if not 1 <= len(ENTRY) <= 199:
        print(f"entry length {len(ENTRY)} is outside the 1-199 gate", file=sys.stderr)
        return 1
    if "\n" in ENTRY or "\r" in ENTRY:
        print("entry must be a single line", file=sys.stderr)
        return 1

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")

    expected = (ENTRY + "\n").encode("utf-8")
    with open(output_path, "wb") as handle:
        handle.write(expected)

    with open(output_path, "rb") as handle:
        actual = handle.read()
    if actual != expected:
        print("read-back verification failed: bytes differ", file=sys.stderr)
        return 1

    print(f"wrote {output_path} ({len(ENTRY)} characters, one line)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
