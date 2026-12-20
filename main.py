#!/usr/bin/env python3
"""One Line From a Houseplant That Has Given Up.

Writes a single line, spoken by a houseplant that has given up,
to /output/entry.txt (UTF-8, one line, 1-160 characters).

Pure Python 3.13 standard library. No network access.
"""

import os
import stat

LINE = "Keep the new plant. I stopped waiting for water in April."


def main() -> None:
    assert 1 <= len(LINE) <= 160, f"line is {len(LINE)} chars, must be 1-160"
    assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"
    assert LINE.strip() == LINE and LINE.strip(), "line must not be blank"

    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
