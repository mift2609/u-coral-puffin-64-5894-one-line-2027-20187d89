#!/usr/bin/env python3
"""One Line, 2027 — writes a single bold prediction to /output/entry.txt.

Stdlib only. Honors MAKEFUN_OUTPUT_DIR, falling back to /output.
"""

import os
import stat

LINE = (
    "Bitcoin hits $250,000 in 2027, and the only people still calling it a "
    "bubble are the ones who sold it to buy gold in 2025."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    os.chmod(path, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
