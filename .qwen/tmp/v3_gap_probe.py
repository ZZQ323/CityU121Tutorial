# -*- coding: utf-8 -*-
"""Probe for v3 gap report: verifies coverage of all framework anchors,
verdict values, source anchors, fix blocks and summary counts."""
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")

ROOT = r"D:\Projects\one2oneTutorial"
QT_DIR = os.path.join(ROOT, "cityU", "CS5285", "QuestionTypes")
REPORT = os.path.join(ROOT, "cityU", "CS5285", "cheatSheet", "v3差距报告.md")
QT_FILES = [
    "认证协议答题框架.md",
    "块模式答题框架.md",
    "网络协议安全答题框架.md",
    "计算机安全答题框架.md",
    "密钥管理答题框架.md",
    "无线与计算扫尾答题框架.md",
]
REF_FILES = [
    "CS5285_期末考场速查_中英对照_全考点密排版_.pdf",
    "CS5285_cheat sheet_v2.pdf",
    "5285final20.pdf",
    "5285cheatsheet.docx",
]
EXTRACTS = {
    1: [os.path.join(ROOT, ".qwen", "tmp", "cmp_ref1r.txt")],
    2: [os.path.join(ROOT, ".qwen", "tmp", "cmp_ref2r.txt")],
    3: [os.path.join(ROOT, ".qwen", "tmp", "cmp_ref3-1.png"),
        os.path.join(ROOT, ".qwen", "tmp", "cmp_ref3-2.png")],
    4: [os.path.join(ROOT, ".qwen", "tmp", "cmp_ref4.txt")],
}
VERDICTS = ("已覆盖", "部分", "缺失", "矛盾")
MAX_FIX = 450

errs = []

anchors = set()
for fn in QT_FILES:
    with open(os.path.join(QT_DIR, fn), encoding="utf-8") as f:
        for i, line in enumerate(f, 1):
            if line.startswith("**一、考过**"):
                anchors.add((fn, i))

qt_rows, ref_rows, headings = [], {}, []
with open(REPORT, encoding="utf-8") as f:
    for raw in f:
        line = raw.rstrip("\n")
        if line.startswith("## "):
            headings.append(line)
        if not (line.startswith("| QT-") or line.startswith("| REF-")):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) != 6:
            errs.append("ROW_CELLS=%d %s" % (len(cells), cells[0]))
            continue
        if line.startswith("| QT-"):
            qt_rows.append(cells)
        else:
            m = re.match(r"REF-(\d)-\d+$", cells[0])
            if not m:
                errs.append("BAD_REF_ID " + cells[0])
                continue
            ref_rows.setdefault(int(m.group(1)), []).append(cells)

QT_ROWS = len(qt_rows)
JUDGED = sum(1 for c in qt_rows if c[3] in VERDICTS)

src_set = set()
for c in qt_rows:
    m = re.match(r"^(.+?):(\d+)$", c[1])
    if not m:
        errs.append("BAD_ANCHOR " + c[1])
        continue
    key = (m.group(1), int(m.group(2)))
    if key in src_set:
        errs.append("DUP_ANCHOR " + c[1])
    src_set.add(key)
SRC_OK = 1 if (src_set == anchors and QT_ROWS == len(anchors)) else 0
if not SRC_OK:
    errs.append("ANCHORS missing=%s extra=%s" % (sorted(anchors - src_set), sorted(src_set - anchors)))

all_ref = [r for k in sorted(ref_rows) for r in ref_rows[k]]
FIX_OK = 1
for c in qt_rows + all_ref:
    verdict = c[3]
    if verdict not in ("缺失", "矛盾"):
        continue
    fix = c[5]
    page_ok = (not c[0].startswith("REF-")) or bool(c[1] and c[1] != "—")
    if not fix or fix == "—" or (len(fix) > MAX_FIX and "需补图" not in fix) or not page_ok:
        FIX_OK = 0
        errs.append("FIX_FAIL " + c[0])
    if verdict == "矛盾" and ("v3:" not in c[4] or "源:" not in c[4]):
        FIX_OK = 0
        errs.append("CONTRA_QUOTES_MISSING " + c[0])

REF_SHEETS = sum(1 for k in range(1, 5) if ref_rows.get(k))
for k, fn in enumerate(REF_FILES, 1):
    if not any(fn in h for h in headings):
        errs.append("REF_HEADING_MISSING " + fn)
        REF_SHEETS = 0


def counts(rows):
    return [sum(1 for r in rows if r[3] == v) for v in VERDICTS]


def summary_line(prefix):
    with open(REPORT, encoding="utf-8") as f:
        for raw in f:
            if raw.startswith(prefix):
                cells = [c.strip() for c in raw.strip().strip("|").split("|")]
                try:
                    return [int(x) for x in cells[1:6]]
                except ValueError:
                    return None
    return None


qt_sum = summary_line("| QuestionTypes 83 条 |")
ref_sum = summary_line("| 参考 cheatsheet 知识点 |")
SUMMARY_OK = 1
if qt_sum != counts(qt_rows) + [QT_ROWS]:
    SUMMARY_OK = 0
    errs.append("QT_SUMMARY %s != %s" % (qt_sum, counts(qt_rows) + [QT_ROWS]))
if ref_sum != counts(all_ref) + [len(all_ref)]:
    SUMMARY_OK = 0
    errs.append("REF_SUMMARY %s != %s" % (ref_sum, counts(all_ref) + [len(all_ref)]))

ext_count = 0
ne_count = 0
for k in range(1, 5):
    paths = EXTRACTS[k]
    if all(os.path.exists(p) for p in paths):
        ext_count += 1
        if all(os.path.getsize(p) > 0 for p in paths):
            ne_count += 1
        else:
            errs.append("EMPTY_EXTRACT ref%d" % k)
    else:
        errs.append("MISSING_EXTRACT ref%d" % k)

print("QT_ROWS=%d JUDGED=%d REF_SHEETS=%d FIX_OK=%d SRC_OK=%d SUMMARY_OK=%d"
      % (QT_ROWS, JUDGED, REF_SHEETS, FIX_OK, SRC_OK, SUMMARY_OK))
print("EXTRACTS=%d NONEMPTY=%d" % (ext_count, ne_count))
print("qt_counts=%s ref_counts=%s anchors=%d" % (counts(qt_rows), counts(all_ref), len(anchors)))
for e in errs:
    print("ERR " + e)
ok = (QT_ROWS == len(anchors) == 83 and JUDGED == QT_ROWS and REF_SHEETS == 4
      and FIX_OK == 1 and SRC_OK == 1 and SUMMARY_OK == 1
      and ext_count == 4 and ne_count == 4)
print("PROBE_OK=%d" % (1 if ok else 0))
sys.exit(0 if ok else 1)
