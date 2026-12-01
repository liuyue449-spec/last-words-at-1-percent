#!/usr/bin/env python3
"""Last Words at 1 Percent -- make.fun entry.

Writes one line of last words from a phone at 1% battery to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set).

The gate requires UTF-8 text of 1 to 200 characters, a single line,
not only white space. The program writes exactly the line below,
with no trailing newline, and checks those conditions before exiting.

/output is a mount point in the grading sandbox: this program never
deletes or recreates the output directory itself, it only creates it
if missing and writes entry.txt inside it.
"""

import os
import sys

# Second draft, sharpened: the same confession cut to three short beats,
# so the punchline lands on the last sentence instead of trailing off
# in an em-dash clause. Tighter, and the parallel "Tell her ... Tell her"
# reads like a phone dictating its will as it dies.
LINE = "I die with 63 unread texts from your mother. Tell her I loved her. Tell her I never read one."


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = LINE
    if not (1 <= len(text) <= 200):
        print(f"entry is {len(text)} characters, must be 1-200", file=sys.stderr)
        return 1
    if text.strip() == "" or "\n" in text or "\r" in text:
        print("entry must be a single non-blank line", file=sys.stderr)
        return 1
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
