#!/usr/bin/env python3
"""News-image entry (Python 3.13, standard library only).

Writes the day's news image to /output/entry.png. The image is the
entry.png beside this file: a front page drawn for Saturday 28 November
2026 (see render.py, which drew it at build time). The program copies it
byte for byte, so two runs write identical bytes and it needs no network.

Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))

OUT_DIR.mkdir(parents=True, exist_ok=True)
shutil.copyfile(HERE / "entry.png", OUT_DIR / "entry.png")
