# -*- coding: utf-8 -*-
"""Compare docx package entries between v3 and v3.1 and show XML-level differences."""
import difflib
import os
import re
import sys
import zipfile

sys.stdout.reconfigure(encoding="utf-8")
BASE = r"D:\Projects\one2oneTutorial\cityU\CS5285\cheatSheet"
A = os.path.join(BASE, "CS5285_期末考场速查_v3.docx")
B = os.path.join(BASE, "CS5285_期末考场速查_v3.1.docx")

with zipfile.ZipFile(A) as za, zipfile.ZipFile(B) as zb:
    ea = {i.filename: (i.file_size, i.date_time) for i in za.infolist()}
    eb = {i.filename: (i.file_size, i.date_time) for i in zb.infolist()}
    print("entries v3=%d v3.1=%d" % (len(ea), len(eb)))
    print("only in v3  :", sorted(set(ea) - set(eb)))
    print("only in v3.1:", sorted(set(eb) - set(ea)))
    for name in sorted(set(ea) & set(eb)):
        if ea[name][0] != eb[name][0]:
            print("SIZE DIFF %-28s v3=%d v3.1=%d" % (name, ea[name][0], eb[name][0]))
    for name in sorted(set(ea) & set(eb)):
        da, db = za.read(name), zb.read(name)
        if da == db:
            continue
        print("=" * 10, name)
        sa = da.decode("utf-8", errors="replace")
        sb = db.decode("utf-8", errors="replace")
        ta = re.sub(r">\s*<", ">\n<", sa).splitlines()
        tb = re.sub(r">\s*<", ">\n<", sb).splitlines()
        shown = 0
        for line in difflib.unified_diff(ta, tb, "v3", "v3.1", lineterm="", n=1):
            print(line[:300])
            shown += 1
            if shown >= 80:
                print("... (truncated)")
                break
