# -*- coding: utf-8 -*-
"""After masking font sizes, is document.xml identical? Also list every distinct changed attribute."""
import collections
import difflib
import os
import re
import sys
import zipfile

sys.stdout.reconfigure(encoding="utf-8")
BASE = r"D:\Projects\one2oneTutorial\cityU\CS5285\cheatSheet"
A = os.path.join(BASE, "CS5285_期末考场速查_v3.docx")
B = os.path.join(BASE, "CS5285_期末考场速查_v3.1.docx")


def load(path, name):
    with zipfile.ZipFile(path) as z:
        return z.read(name).decode("utf-8")


def lines(x):
    return re.sub(r">\s*<", ">\n<", x).splitlines()


for name in ("word/document.xml", "word/styles.xml"):
    sa, sb = load(A, name), load(B, name)
    masked_a = re.sub(r'<w:(sz|szCs) w:val="\d+"/>', r"<\1/>", sa)
    masked_b = re.sub(r'<w:(sz|szCs) w:val="\d+"/>', r"<\1/>", sb)
    print("=" * 8, name, "| identical after masking font sizes:", masked_a == masked_b)
    changes = collections.Counter()
    other = []
    for line in difflib.unified_diff(lines(sa), lines(sb), "v3", "v3.1", lineterm="", n=0):
        if line.startswith(("---", "+++", "@@")):
            continue
        m = re.match(r'([-+])\s*<(w:\w+) w:val="([^"]*)"', line)
        if m:
            changes[(m.group(2), line[0], m.group(3))] += 1
        else:
            other.append(line[:200])
    print("attribute-line changes:")
    for (tag, sign, val), n in sorted(changes.items()):
        print("   %s %s val=%s  x%d" % (sign, tag, val, n))
    print("other changed lines (%d):" % len(other))
    for x in other[:40]:
        print("   " + x)

# page setup / columns in each file
for label, path in (("v3", A), ("v3.1", B)):
    x = load(path, "word/document.xml")
    sects = re.findall(r"<w:sectPr.*?</w:sectPr>", x, flags=re.S)
    print("=" * 8, label, "sectPr count:", len(sects))
    for s in sects:
        print("   ", re.sub(r"\s+", " ", s)[:400])
    sizes = collections.Counter(re.findall(r'<w:sz w:val="(\d+)"/>', x))
    print("    font sizes (half-pt):", dict(sizes))
    sp = collections.Counter(re.findall(r'<w:spacing [^>]*/>', x))
    print("    spacing variants:", len(sp), list(sp.items())[:4])
