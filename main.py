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
import sys


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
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
