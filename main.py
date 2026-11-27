#!/usr/bin/env python3
"""Publish the finished front page as the competition deliverable.

The entry image lives next to this script as ``entry.png``. This program
places a copy of it in the output folder the competition harness
provides (``$MAKEFUN_OUTPUT_DIR``, or ``/output`` when that variable is
unset) and refuses to finish unless the copy is provably the same
picture: a genuine PNG, exactly 1024 by 1024 pixels, byte for byte.

Standard library only; no network access is needed or used.
"""

import hashlib
import os
import shutil
import struct
import sys
from pathlib import Path

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
IHDR_TAG = b"IHDR"
SIDE = 1024
DEFAULT_OUTPUT = "/output"


def abort(reason):
    """Report a failure in plain language and stop with a non-zero status."""
    print(f"main.py: {reason}", file=sys.stderr)
    raise SystemExit(1)


def fingerprint(png_path):
    """Return the SHA-256 of a file after proving it is a 1024x1024 PNG.

    Reads the 8-byte PNG signature and then the width and height stored
    in the IHDR chunk (bytes 16..23 of the file). Anything that is not
    a real PNG, or is the wrong size, is rejected here, before any
    copy is attempted.
    """
    raw = png_path.read_bytes()
    if raw[: len(PNG_SIGNATURE)] != PNG_SIGNATURE:
        abort(f"{png_path} is not a PNG file (bad signature)")
    if len(raw) < 24 or raw[12:16] != IHDR_TAG:
        abort(f"{png_path} has no readable PNG header")
    width, height = struct.unpack(">II", raw[16:24])
    if (width, height) != (SIDE, SIDE):
        abort(f"{png_path} is {width}x{height}, expected {SIDE}x{SIDE}")
    return hashlib.sha256(raw).hexdigest()


def main():
    source_dir = os.environ.get("MAKEFUN_SOURCE_DIR") or str(
        Path(__file__).resolve().parent
    )
    original = Path(source_dir) / "entry.png"
    if not original.is_file():
        abort(f"missing source image: {original}")
    before = fingerprint(original)

    target_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", DEFAULT_OUTPUT))
    target_dir.mkdir(parents=True, exist_ok=True)
    target = target_dir / "entry.png"
    shutil.copyfile(original, target)

    after = fingerprint(target)
    if before != after:
        abort(f"copy mismatch: {target} differs from {original}")
    print(f"wrote {target} ({SIDE}x{SIDE} PNG, sha256 {after})")


if __name__ == "__main__":
    main()
