#!/usr/bin/env python3
"""Entry point: produce the one-page newspaper image at /output/entry.png.

The page is painted deterministically by paint_front.py (Pillow only, no
network, no clock). The painter takes its destination as an argument, so
nothing is ever written into the repository directory itself — on the
grader that directory is read-only, and an attempt to write there used
to fail the whole run. This script just hands the scorer's path to the
painter and checks the file landed.
"""
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
DEST = "/output/entry.png"


def main():
    os.makedirs(os.path.dirname(DEST), exist_ok=True)
    subprocess.run(
        [sys.executable, os.path.join(HERE, "paint_front.py"), DEST],
        check=True, cwd=HERE)
    size = os.path.getsize(DEST)
    if size <= 0:
        raise SystemExit("painter finished but %s is empty" % DEST)
    print("wrote %s (%d bytes)" % (DEST, size))


if __name__ == "__main__":
    main()
