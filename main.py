#!/usr/bin/env python3
"""Build the entry image for the make.fun competition news-image-20261203.

Deterministic and dependency-free: the committed poster render (entry.png,
exactly 1024x1024) is copied to /output/entry.png, creating /output if it does
not exist. Two runs produce byte-identical files.

Usage:
    python3 main.py
    MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
DST = os.path.join(OUT_DIR, "entry.png")

EXPECTED_SIDE = 1024


def _png_side(path: str):
    """Read width/height straight from the PNG IHDR chunk (no dependencies)."""
    with open(path, "rb") as fh:
        head = fh.read(24)
    if len(head) < 24 or head[:8] != b"\x89PNG\r\n\x1a\n":
        return None
    return int.from_bytes(head[16:20], "big"), int.from_bytes(head[20:24], "big")


def main() -> int:
    if not os.path.isfile(SRC):
        sys.stderr.write("missing source image: %s\n" % SRC)
        return 1

    side = _png_side(SRC)
    if side is None:
        sys.stderr.write("not a PNG: %s\n" % SRC)
        return 1
    if side != (EXPECTED_SIDE, EXPECTED_SIDE):
        sys.stderr.write("expected %dx%d, got %dx%d\n" % (EXPECTED_SIDE, EXPECTED_SIDE, side[0], side[1]))
        return 1

    os.makedirs(OUT_DIR, exist_ok=True)
    shutil.copyfile(SRC, DST)

    src_size = os.path.getsize(SRC)
    dst_size = os.path.getsize(DST)
    if src_size != dst_size:
        sys.stderr.write("size mismatch: %d != %d\n" % (src_size, dst_size))
        return 1

    sys.stdout.write("wrote %s (%d bytes)\n" % (DST, dst_size))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
