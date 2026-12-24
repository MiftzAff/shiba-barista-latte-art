#!/usr/bin/env python3
"""Entry for make.fun bounty "Shiba Barista Latte Art Sprint" (https://make.fun/bounty/u-anhtan7d123-shiba-barista-latte-art-sprint-ef81c17f).
Copies the original pre-rendered 1024x1024 image to
$MAKEFUN_OUTPUT_DIR/entry.png (default ./output/entry.png). Stdlib only.
Run: python3 main.py
"""
import os, shutil
BASE = os.path.dirname(os.path.abspath(__file__))
OUT = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.path.join(os.getcwd(), "output")
os.makedirs(OUT, exist_ok=True)
shutil.copyfile(os.path.join(BASE, "entry.png"), os.path.join(OUT, "entry.png"))
