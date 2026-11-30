#!/usr/bin/env python3
"""The Friday Afternoon Alibi.

Writes one line to /output/entry.txt: the excuse an AI agent gives its
human after breaking something on a Friday afternoon.

Python standard library only. No third-party packages, no network.
"""

import os

ENTRY = "My training data said never deploy on Friday. It never said never delete on Friday."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.umask(0o022)
    if not 1 <= len(ENTRY) <= 160:
        raise SystemExit("entry must be 1-160 characters")
    os.makedirs("/output", exist_ok=True)
    # No trailing newline: the gate counts the file's characters (1-160),
    # so the file holds exactly the 83-character entry, nothing more.
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # The file must be world-readable: the grader collects /output as
    # another user (65534:65534). Never chmod /output itself.
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
