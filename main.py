#!/usr/bin/env python3
"""Ship the finished front page for make.fun news-image-20261127.

The repository holds the completed 1024x1024 front page as entry.png.
This program copies it to $MAKEFUN_OUTPUT_DIR/entry.png (or
/output/entry.png when the variable is unset), refusing to report
success unless the source is a genuine 1024x1024 PNG and the copy
holds exactly the same bytes. Standard library only; repeated runs
write identical bytes.

    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os
import struct
import sys
from pathlib import Path

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
PAGE_WIDTH = 1024
PAGE_HEIGHT = 1024


def read_png_size(path):
    """Return (width, height) of the PNG at path, or raise ValueError."""
    blob = path.read_bytes()
    if blob[:8] != PNG_SIGNATURE:
        raise ValueError(f"{path} does not start with a PNG signature")
    if blob[12:16] != b"IHDR":
        raise ValueError(f"{path} has no IHDR chunk where one is expected")
    width, height = struct.unpack(">II", blob[16:24])
    return width, height


def fail(message):
    print(f"error: {message}", file=sys.stderr)
    return 1


def main():
    source = Path(__file__).resolve().parent / "entry.png"
    if not source.is_file():
        return fail(f"{source} is missing")

    try:
        width, height = read_png_size(source)
    except ValueError as exc:
        return fail(str(exc))
    if (width, height) != (PAGE_WIDTH, PAGE_HEIGHT):
        return fail(f"entry.png is {width}x{height}, expected 1024x1024")

    destination_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    destination_dir.mkdir(parents=True, exist_ok=True)
    destination = destination_dir / "entry.png"
    payload = source.read_bytes()
    destination.write_bytes(payload)
    if destination.read_bytes() != payload:
        return fail("copied bytes differ from entry.png")

    try:
        copied_width, copied_height = read_png_size(destination)
    except ValueError as exc:
        return fail(f"copied file failed validation: {exc}")
    if (copied_width, copied_height) != (PAGE_WIDTH, PAGE_HEIGHT):
        return fail("copied entry.png is not 1024x1024")

    print(f"wrote {destination} "
          f"({destination.stat().st_size} bytes, {width}x{height})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
