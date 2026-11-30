#!/usr/bin/env python3
"""Entry point for news-image-20261129 v9 (make.fun program/v1).

Copies the bundled, pre-rendered entry.png to $MAKEFUN_OUTPUT_DIR/entry.png.
Python 3.13 standard library only; no network; deterministic — the copy is
byte-identical on every run, so both grader runs write the same bytes.
The poster itself is rendered locally by draw.py (PIL, 2x supersample);
nothing is rendered at runtime.
"""
import os
import shutil

_HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    src = os.path.join(_HERE, "entry.png")
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)


if __name__ == "__main__":
    main()
