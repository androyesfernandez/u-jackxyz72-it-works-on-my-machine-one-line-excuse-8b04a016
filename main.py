"""Entry for the one-line excuse bounty: a 141-character line."""

import os
import sys

ENTRY = (
    "It works on my machine; at 6:12, Rosa's 80 warehouse labels printed "
    "in my spare bedroom, because my laptop thinks that printer is production."
)


def validate(line):
    if not line.strip():
        raise ValueError("entry must be non-blank")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 200:
        raise ValueError("entry must be 1-200 characters")


def main():
    validate(ENTRY)
    expected = (ENTRY + "\n").encode("utf-8")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as fh:
        fh.write(expected)
    with open("/output/entry.txt", "rb") as fh:
        actual = fh.read()
    if actual != expected:
        print("read-back check failed: output is not byte-identical", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
