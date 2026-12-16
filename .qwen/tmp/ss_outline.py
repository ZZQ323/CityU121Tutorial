# -*- coding: utf-8 -*-
"""Per-page outline of the stu-share extracts: first 2 non-empty lines of each page."""
import glob
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
TMP = r"D:\Projects\one2oneTutorial\.qwen\tmp"
for path in sorted(glob.glob(os.path.join(TMP, "ss_??.txt"))):
    with open(path, encoding="utf-8", errors="replace") as f:
        pages = f.read().split("\f")
    print("=" * 20, os.path.basename(path), "pages=%d" % (len(pages) - (1 if pages[-1].strip() == "" else 0)))
    for i, pg in enumerate(pages, 1):
        if not pg.strip():
            continue
        lines = [ln.strip() for ln in pg.splitlines() if ln.strip()]
        head = " | ".join(ln[:70] for ln in lines[:2])
        print("p%-3d %s" % (i, head))
