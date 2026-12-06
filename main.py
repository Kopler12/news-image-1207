#!/usr/bin/env python3
"""Entry point: write the one-page newspaper image to /output/entry.png.

The page is painted deterministically by paint_front.py (Pillow only, no
network, no clock). This script runs the painter and places its PNG at
/output/entry.png, the path the sealed scorer checks.
"""
import os
import shutil
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    os.makedirs("/output", exist_ok=True)
    subprocess.run([sys.executable, os.path.join(HERE, "paint_front.py")],
                   check=True, cwd=HERE)
    shutil.copy(os.path.join(HERE, "entry.png"), "/output/entry.png")
    size = os.path.getsize("/output/entry.png")
    print("wrote /output/entry.png (%d bytes)" % size)


if __name__ == "__main__":
    main()
