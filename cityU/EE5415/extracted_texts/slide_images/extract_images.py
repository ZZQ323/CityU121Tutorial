# -*- coding: utf-8 -*-
"""Extract every image object from the 14 EE5415 course PDFs into slide_images/<deck>/.

Run:  python "D:\\Projects\\one2oneTutorial\\cityU\\EE5415\\期末考试\\slide_images\\extract_images.py"

Notes
- `pdfimages -png -p <pdf> <prefix>` -> files named <deck>-<page:03d>-<num:03d>.png
- Existing deck directories are wiped first so a re-run is clean (no stale files).
- Source PDFs are only read, never modified.
"""
import io
import os
import shutil
import subprocess
import sys

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")

ROOT = r"D:\Projects\one2oneTutorial\cityU\EE5415"
IMG = os.path.join(ROOT, "期末考试", "slide_images")
SRC_DIRS = [os.path.join(ROOT, "canvas_files"), os.path.join(ROOT, "机考")]

os.makedirs(IMG, exist_ok=True)

# wipe previous deck folders (keeps manifest.md / scripts)
for d in os.listdir(IMG):
    p = os.path.join(IMG, d)
    if os.path.isdir(p):
        shutil.rmtree(p)

pdfs = []
for d in SRC_DIRS:
    if not os.path.isdir(d):
        continue
    for f in sorted(os.listdir(d)):
        if f.lower().endswith(".pdf"):
            pdfs.append(os.path.join(d, f))

total = 0
for pdf in pdfs:
    deck = os.path.splitext(os.path.basename(pdf))[0]
    ddir = os.path.join(IMG, deck)
    os.makedirs(ddir, exist_ok=True)
    prefix = os.path.join(ddir, deck)
    r = subprocess.run(["pdfimages", "-png", "-p", pdf, prefix],
                       capture_output=True, text=True)
    n = len([x for x in os.listdir(ddir) if x.lower().endswith(".png")])
    total += n
    print("%-42s rc=%d  png=%d" % (deck, r.returncode, n))

print("decks:", len(pdfs), " total png:", total)
