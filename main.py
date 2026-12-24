#!/usr/bin/env python3
"""Proud Cat, Obvious Crime Scene: copy the wordless illustration out."""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
DST = "/output/entry.png"


def main():
    # Fail loudly rather than emit a missing or oversized picture:
    # the gate wants a whole PNG of at most 1 MiB.
    size = os.path.getsize(SRC)
    if not 0 < size <= 1_048_576:
        raise SystemExit(f"entry.png is {size} bytes, outside the gate")
    with open(SRC, "rb") as fh:
        if fh.read(8) != b"\x89PNG\r\n\x1a\n":
            raise SystemExit("entry.png is not a PNG")
    os.makedirs(os.path.dirname(DST), exist_ok=True)
    shutil.copyfile(SRC, DST)


if __name__ == "__main__":
    main()
