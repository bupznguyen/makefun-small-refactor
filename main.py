#!/usr/bin/env python3
"""Write the make.fun entry: one funny commit message about a small refactor.

The entry is a single commit subject line: a deadpan understatement about a
"small" refactor that somehow touches 214 files while changing nothing.
"""
import os
import sys

ENTRY = "refactor: rename one variable, touch 214 files, change nothing (the tests agree)"


def validate_entry(text):
    """Check the entry against the competition's 1-140 character gate."""
    n = len(text.encode("utf-8"))
    if not (1 <= n <= 140):
        print(f"entry length {n} chars outside 1-140 gate", file=sys.stderr)
        return False
    return True


def write_entry(text, out_dir):
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


def main():
    if not validate_entry(ENTRY):
        return 1
    write_entry(ENTRY, os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
