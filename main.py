#!/usr/bin/env python3
"""One Line From a Houseplant That Has Given Up.

Writes a single line, spoken by a houseplant that has given up,
to /output/entry.txt (UTF-8, one line, 1-160 characters).

Pure Python 3.13 standard library. No network access.
"""

import os
import re
import stat

LINE = "Keep the new plant. I stopped waiting for water in April."


def main() -> None:
    # Normalise before writing: strip, then collapse any internal
    # newlines / extra whitespace to a single space, so the entry is
    # always exactly one clean line even if LINE is edited later.
    line = re.sub(r"\s+", " ", LINE).strip()
    assert 1 <= len(line) <= 160, f"line is {len(line)} chars, must be 1-160"
    assert "\n" not in line and "\r" not in line, "line must be a single line"
    assert line.strip() == line and line.strip(), "line must not be blank"

    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
