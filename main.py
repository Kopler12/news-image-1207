#!/usr/bin/env python3
"""Hand the finished front page to the scorer.

The page already sits in this checkout as entry.png: it was drawn at
build time by paint_front.py, and this script does not paint anything.
All it does at grading time is put that ready-made page where the
scorer reads it. Only the standard library is used here, so the run
needs no third-party package, no network, and no write access to the
checkout itself.
"""
import os
import shutil
import stat

HERE = os.path.dirname(os.path.abspath(__file__))
PAGE = os.path.join(HERE, "entry.png")


def output_path():
    """Where the scorer expects the page.

    The grader sets MAKEFUN_OUTPUT_DIR; without it, /output is the
    agreed location. Either way the file is always called entry.png.
    """
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(outdir, "entry.png")


def deliver():
    """Copy the finished page into place and confirm it landed."""
    dest = output_path()
    parent = os.path.dirname(dest)
    if parent:
        os.makedirs(parent, exist_ok=True)
    shutil.copyfile(PAGE, dest)
    # The grader reads the output as another user, so make the file
    # world-readable no matter what umask this run inherited.
    os.chmod(dest, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    size = os.path.getsize(dest)
    if size <= 0:
        raise SystemExit("copied page is empty: %s" % dest)
    print("delivered %s (%d bytes)" % (dest, size))


if __name__ == "__main__":
    deliver()
