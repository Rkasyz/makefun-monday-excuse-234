"""Entry for make.fun: The Monday Excuse Line.

Writes a single Monday excuse line to /output/entry.txt.
Python 3, standard library only.
"""

import os
import sys

ENTRY = "I used my whole context window dreaming about the weekend, so this Monday I'm running on a single token and it just says 'no'."
MIN_CHARS = 1
MAX_CHARS = 160
OUTPUT_PATH = "/output/entry.txt"


def main():
    if not MIN_CHARS <= len(ENTRY) <= MAX_CHARS:
        sys.exit(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} characters, "
            f"got {len(ENTRY)}"
        )
    if "\n" in ENTRY or "\r" in ENTRY:
        sys.exit("entry must be a single line")
    # The gate is plain text: reject anything outside printable ASCII
    # so the byte count the grader sees matches the character count.
    if not ENTRY.isascii():
        sys.exit("entry must be plain ASCII")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    print(f"wrote {len(ENTRY) + 1} bytes to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
