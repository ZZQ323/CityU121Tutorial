# -*- coding: utf-8 -*-
"""Compact profile of each stu-share doc: position paragraph, source table, inferred points, self-test count."""
import glob
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
TMP = r"D:\Projects\one2oneTutorial\.qwen\tmp"


def squash(parts):
    return re.sub(r"\s+", " ", "".join(parts)).strip()


for path in sorted(glob.glob(os.path.join(TMP, "ss_??.txt"))):
    with open(path, encoding="utf-8", errors="replace") as f:
        lines = [ln.strip() for ln in f.read().splitlines()]
    lines = [ln for ln in lines if ln and "课件扩展讲解.md" not in ln]
    name = os.path.basename(path)
    print("=" * 12, name)
    # 1) position paragraph
    for i, ln in enumerate(lines):
        if ln.startswith("本章在整门课中的位置"):
            buf = [ln]
            j = i + 1
            while j < len(lines) and len(squash(buf)) < 420 and not re.match(r"^(材料来源|学完本章|中英术语)", lines[j]):
                buf.append(lines[j])
                j += 1
            print("[位置] " + squash(buf)[:420])
            break
    # 2) source table
    for i, ln in enumerate(lines):
        if ln == "材料来源":
            blk = [re.sub(r"\.pdf$", "", x)[:44] for x in lines[i + 1:i + 18]]
            blk = [x for x in blk if not re.match(r"^\d{4}-\d{2}-\d{2}$", x)]
            print("[来源] " + " / ".join(blk)[:420])
            break
    # 3) inferred exam points
    pts = [ln for ln in lines if ln.startswith("推断考点")]
    print("[推断考点 %d]" % len(pts))
    for x in pts:
        print("   - " + x[:110])
    # 4) self tests
    kinds = [ln for ln in lines if ln.startswith("考查能力")]
    print("[自测题 %d] %s" % (len(kinds), " ".join(k.replace("考查能力：", "") for k in kinds)))
    print("[错因分析 %d 处]" % sum(1 for ln in lines if "错因分析" in ln))
