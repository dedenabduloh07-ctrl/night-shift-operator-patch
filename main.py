"""Night Shift Operator mission patch entrypoint.

The judged artifact is the committed ``art.png`` illustration: a
high-contrast retro-futuristic mission patch for an autonomous
night-shift AI operator.  This program validates that image and
copies it, byte for byte, to ``entry.png`` in the output directory
the grader provides (``$MAKEFUN_OUTPUT_DIR``, default ``/output``).

Standard library only, so the grader run needs no installed
packages and produces exactly the committed bytes every time.
"""

import hashlib
import os
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "art.png")
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
EXPECTED_WIDTH = 1024
EXPECTED_HEIGHT = 1024
MAX_BYTES = 1024 * 1024


def read_source(path):
    """Return the committed patch image bytes, or exit with a reason."""
    if not os.path.isfile(path):
        sys.exit("missing committed artwork: %s" % path)
    with open(path, "rb") as handle:
        return handle.read()


def check_png(data):
    """Check the gate's shape: a whole 1024x1024 PNG under 1 MiB."""
    if len(data) > MAX_BYTES:
        sys.exit("artwork is %d bytes, over the 1 MiB cap" % len(data))
    if not data.startswith(PNG_SIGNATURE):
        sys.exit("artwork does not start with the PNG signature")
    # The IHDR chunk follows the signature: length, type, then the
    # width and height as big-endian 32-bit integers.
    if data[12:16] != b"IHDR":
        sys.exit("artwork has no IHDR chunk after the signature")
    width, height = struct.unpack(">II", data[16:24])
    if (width, height) != (EXPECTED_WIDTH, EXPECTED_HEIGHT):
        sys.exit(
            "artwork is %dx%d, expected %dx%d"
            % (width, height, EXPECTED_WIDTH, EXPECTED_HEIGHT)
        )
    return width, height


def write_entry(data, out_dir):
    """Write the validated bytes to ``entry.png`` and verify them."""
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.png")
    with open(target, "wb") as handle:
        handle.write(data)
    with open(target, "rb") as handle:
        written = handle.read()
    if hashlib.sha256(written).digest() != hashlib.sha256(data).digest():
        sys.exit("written entry.png differs from the committed artwork")
    return target


def main():
    data = read_source(SOURCE)
    width, height = check_png(data)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    target = write_entry(data, out_dir)
    print("wrote %s (%dx%d, %d bytes)" % (target, width, height, len(data)))


if __name__ == "__main__":
    main()
