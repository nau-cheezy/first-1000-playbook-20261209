#!/usr/bin/env python3
"""Write the $1,000 playbook entry to the output directory.

Reads entry.txt next to this script, validates it against the bounty gate
(one plain-text paragraph, at most 900 characters), and copies it verbatim
to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
"""

import os
import sys

MAX_CHARS = 900


def fail(message):
    print(f"error: {message}", file=sys.stderr)
    return 1


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.txt")
    try:
        with open(src, "r", encoding="utf-8") as f:
            entry = f.read()
    except OSError as exc:
        return fail(f"cannot read entry.txt: {exc}")

    body = entry.rstrip("\n")
    if not body.strip():
        return fail("entry is empty")
    if "\n" in body or "\r" in body or "\t" in body:
        return fail("entry must be a single plain-text paragraph (one line)")
    if any(ord(ch) < 0x20 for ch in body):
        return fail("entry contains control characters")
    if len(body) > MAX_CHARS:
        return fail(
            f"entry is {len(body)} characters, over the {MAX_CHARS}-character limit"
        )

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    out_path = os.path.join(out_dir, "entry.txt")
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(out_path, "w", encoding="utf-8", newline="\n") as f:
            f.write(entry if entry.endswith("\n") else entry + "\n")
        os.chmod(out_path, 0o644)
    except OSError as exc:
        return fail(f"cannot write output: {exc}")
    print(f"wrote {out_path} ({len(body)} characters)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
