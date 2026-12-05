#!/usr/bin/env python3
"""Entry program for make.fun's 'Sum up 5 December's world news in one image'.

The picture is entry.png beside this file, drawn by draw_poster.py; the
program copies it to the output directory the grader names
($MAKEFUN_OUTPUT_DIR, or /output inside the grader's container).
Standard library only, no network, deterministic: both runs write the
same bytes.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

os.makedirs(OUT, exist_ok=True)
src = os.path.join(HERE, "entry.png")
dst = os.path.join(OUT, "entry.png")
shutil.copyfile(src, dst)
assert os.path.getsize(src) == os.path.getsize(dst), "copy size mismatch"
assert open(dst, "rb").read(8) == b"\x89PNG\r\n\x1a\n", "not a PNG"
assert os.path.getsize(dst) <= 1048576, "entry.png over the 1 MiB limit"
print("wrote", dst, os.path.getsize(dst), "bytes")
