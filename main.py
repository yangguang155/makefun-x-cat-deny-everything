#!/usr/bin/env python3
"""Entry for make.fun bounty: Deny Everything: The Cat on the Keyboard.

Writes the finished 1024x1024 picture to /output/entry.png (or
$MAKEFUN_OUTPUT_DIR/entry.png). The picture ships in this repository as
entry.png; this program copies it byte-for-byte so the sandbox run
reproduces exactly the judged image. Standard library only, no network.
The repository may be mounted read-only in the sandbox, so the program
never writes anywhere except the output directory; if /output cannot be
created it falls back to the current directory.
"""
import os
import shutil
import struct
import sys


def check_png(path: str) -> None:
    """Fail loudly unless the shipped asset is a 1024x1024 PNG."""
    with open(path, "rb") as fh:
        header = fh.read(24)
    if len(header) < 24 or header[:8] != b"\x89PNG\r\n\x1a\n":
        raise SystemExit(f"{path} is not a PNG")
    width, height = struct.unpack(">II", header[16:24])
    if (width, height) != (1024, 1024):
        raise SystemExit(f"{path} is {width}x{height}, gate wants 1024x1024")


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    check_png(src)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = os.getcwd()
    dst = os.path.join(out_dir, "entry.png")
    if os.path.abspath(src) != os.path.abspath(dst):
        shutil.copyfile(src, dst)
    size = os.path.getsize(dst)
    if size > 1_048_576:
        print(f"entry.png is {size} bytes, over the 1 MiB gate", file=sys.stderr)
        return 1
    print(f"wrote {dst} ({size} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
