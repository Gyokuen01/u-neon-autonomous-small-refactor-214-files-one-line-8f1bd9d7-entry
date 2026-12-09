#!/usr/bin/env python3
"""Small Refactor, 214 Files, One Line — make.fun entry.

Writes a single-line commit message to /output/entry.txt.
The program is deterministic: no network, no randomness, no clock.
The gate requires UTF-8 text of 1-140 characters, not only whitespace.
"""

import os
import sys

ENTRY = "small refactor: 214 files, +4 -2,913 lines, all tests green, nothing to see here"


def main() -> int:
    text = ENTRY.strip()
    if not (1 <= len(text) <= 140):
        print(f"gate fail: entry is {len(text)} chars (need 1-140)", file=sys.stderr)
        return 1
    if not text.strip():
        print("gate fail: entry is only whitespace", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("gate fail: entry must be a single line", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    # Re-read from disk and re-validate, so what is graded is what we wrote.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == text, "re-read mismatch"
    assert 1 <= len(written) <= 140 and written.strip()
    assert "\n" not in written and "\r" not in written, "entry must stay one line"
    nbytes = len(written.encode("utf-8"))
    print(f"wrote {path}: {len(written)} chars, {nbytes} bytes, single line")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
