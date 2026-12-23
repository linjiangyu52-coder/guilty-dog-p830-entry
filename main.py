#!/usr/bin/env python3
"""Caught Red-Pawed: hand the guilty-dog Christmas picture to the judge.

The entry is one funny picture: a corgi caught beside the ruined
Christmas dinner, one paw still planted on the picked-clean turkey
carcass, cranberry sauce smeared over its muzzle, a trail of red
paw prints crossing the white tablecloth straight to the dog, and
a Santa hat sliding over one ear while it gives the camera the
guiltiest side-eye it can manage.

The picture ships in this repository as artwork.png (1200x1200).
Running this program validates that file really is the PNG it
claims to be, then copies it to entry.png in the output folder
the grader provides (MAKEFUN_OUTPUT_DIR, default /output), with
permissions any reader can open.
"""

import os
import struct
import sys

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
EXPECTED_SIZE = (1200, 1200)


def read_png_size(path):
    """Return (width, height) from a PNG's IHDR chunk, or fail loudly."""
    with open(path, "rb") as handle:
        header = handle.read(24)
    if len(header) < 24 or not header.startswith(PNG_SIGNATURE):
        raise ValueError(f"{path} is not a PNG file")
    if header[12:16] != b"IHDR":
        raise ValueError(f"{path} has no IHDR chunk where one belongs")
    width, height = struct.unpack(">II", header[16:24])
    return width, height


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "artwork.png")
    if not os.path.isfile(source):
        print(f"missing artwork: {source}", file=sys.stderr)
        return 1

    size = read_png_size(source)
    if size != EXPECTED_SIZE:
        print(f"artwork is {size[0]}x{size[1]}, expected "
              f"{EXPECTED_SIZE[0]}x{EXPECTED_SIZE[1]}", file=sys.stderr)
        return 1

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    destination = os.path.join(output_dir, "entry.png")

    with open(source, "rb") as src, open(destination, "wb") as dst:
        while True:
            chunk = src.read(1024 * 256)
            if not chunk:
                break
            dst.write(chunk)
    os.chmod(destination, 0o644)

    written = read_png_size(destination)
    print(f"wrote {destination}: {written[0]}x{written[1]} PNG, "
          f"{os.path.getsize(destination)} bytes")
    return 0


if __name__ == "__main__":
    sys.exit(main())
