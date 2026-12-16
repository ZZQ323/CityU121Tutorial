# -*- coding: utf-8 -*-
"""Heading-like lines of ss_01..ss_05 (their running header hides the page title)."""
import glob
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
TMP = r"D:\Projects\one2oneTutorial\.qwen\tmp"
HEAD = re.compile(r"^(#{1,4}\s+\S|\d{1,2}\.\d{1,2}(\.\d)?\s+\S|[一二三四五六七八九十]+、\S|第\s*\d+\s*[讲章部分]\b.*)$")
for path in sorted(glob.glob(os.path.join(TMP, "ss_0[1-5].txt"))):
    with open(path, encoding="utf-8", errors="replace") as f:
        lines = f.read().split("\f")
    print("=" * 20, os.path.basename(path))
    for i, pg in enumerate(lines, 1):
        for ln in pg.splitlines():
            s = ln.strip()
            if 4 < len(s) <= 60 and HEAD.match(s) and "课件扩展讲解" not in s:
                print("p%-3d %s" % (i, s))
                break
