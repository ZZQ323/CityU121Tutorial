# -*- coding: utf-8 -*-
"""List every sub-question id found in each final paper text and mark those never cited by the six frameworks."""
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
ROOT = r"D:\Projects\one2oneTutorial"
TMP = os.path.join(ROOT, ".qwen", "tmp")
QT = os.path.join(ROOT, "cityU", "CS5285", "QuestionTypes")
PAPERS = {
    "0102": "ex_CS5285-0102B.txt", "0304": "ex_CS5285-0304B.txt", "0708": "ex_CS5285-0708A.txt",
    "0809": "ex_CS5285-0809A.txt", "0910": "ex_CS5285-0910A.txt", "1011": "ex_CS5285-1011A.txt",
    "1112": "ex_CS5285-1112A.txt", "1314": "ex_CS5285-1314A.txt",
    "2020": "ex_CS5285_Exam_SemA_2020__1_.pdf.txt",
}
YEARS = "(?:f?20?)"  # placeholder, real alternation below
YEAR_RE = r"(?:f?)(0102|0304|0708|0809|0910|1011|1112|1314|2020)|f20"

cited = set()
for fn in os.listdir(QT):
    if not fn.endswith(".md"):
        continue
    with open(os.path.join(QT, fn), encoding="utf-8") as f:
        txt = f.read()
    for m in re.finditer(r"(?:f)(0102|0304|0708|0809|0910|1011|1112|1314)\s*Q?\s*(\d)\s*\(?([a-h])\)?"
                         r"|(0102|0304|0708|0809|0910|1011|1112|1314)\s*Q\s*(\d)\s*\(?([a-h])\)?"
                         r"|(2020|f20)\s*Q\s*(\d)\s*\(?([a-h])\)?", txt):
        g = m.groups()
        if g[0]:
            key = (g[0], g[1], g[2])
        elif g[3]:
            key = (g[3], g[4], g[5])
        else:
            key = ("2020", g[7], g[8])
        cited.add(key)

total = 0
uncited_all = []
for year, fn in PAPERS.items():
    path = os.path.join(TMP, fn)
    with open(path, encoding="utf-8", errors="replace") as f:
        lines = f.read().splitlines()
    qn = None
    found = []
    for ln in lines:
        s = ln.strip()
        m = re.match(r"^(?:Q(?:uestion)?\s*)?(\d{1,2})\s*[\.\):]\s+\S", s)
        if m and not re.match(r"^\d+\s+\d+\s*\(", s):
            qn = int(m.group(1))
            found.append((year, str(qn), None))
            continue
        m = re.match(r"^(?:\d{1,2}\s*)?\(?([a-h])\)\s*(?:\(\d|\S)", s)
        if m and qn is not None and len(s) < 120:
            found.append((year, str(qn), m.group(1)))
    ids = []
    for x in found:
        if x not in ids:
            ids.append(x)
    uncited = [x for x in ids if (x[0], x[1], x[2]) not in cited and (x[2] is not None)]
    total += len(uncited)
    uncited_all.extend(uncited)
    print("%s: ids=%d  uncited=%s" % (year, len(ids), " ".join("Q%s(%s)" % (q, l) for _, q, l in uncited)))
print("CITED_TOTAL=%d  UNCITED_TOTAL=%d" % (len(cited), total))
