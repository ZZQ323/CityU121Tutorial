# -*- coding: utf-8 -*-
"""02/03 去冗余 + 05 两列目录 的判定脚本。

退出码 0 = 四条 Done-when 全部成立；非 0 = 有任意一条不成立（并打印实际数字）。
打印的四行即 goal 的 Done-when 证据行：
  02 mock_answers=0 predict_list=0 topics_A_I=9 index_table=1
  03 dup_markers=0 pointer_lines>=5
  05 toc two_column=1 q49=6/6 q50=23/23 demos51=12/12 groups=10/10
  05 headings=53 gaps=0 deleted_outside_toc=0
"""
import difflib
import io
import os
import re
import sys

BASE = os.path.dirname(os.path.abspath(__file__))
P02 = os.path.join(BASE, "02_知识框架与速查索引.md")
P03 = os.path.join(BASE, "03_MVP_MVVM_MVI_专题.md")
P05 = os.path.join(BASE, "05_考点问答全集.md")
PBASE = os.path.join(BASE, "_baseline_05_before_toc.md")


def read(p):
    raw = io.open(p, "rb").read()
    bom = raw.startswith(b"\xef\xbb\xbf")
    return raw.decode("utf-8-sig") if bom else raw.decode("utf-8")


def lines_of(p):
    return [l[:-1] if l.endswith("\r") else l for l in read(p).split("\n")]


def first_table(sec):
    rows = []
    started = False
    for l in sec:
        if l.startswith("|"):
            started = True
            rows.append([c.strip() for c in l.strip().strip("|").split("|")])
        elif started:
            break
    return rows


failures = []

# ------------------------------------------------------------------ 02
l02 = lines_of(P02)
mock_answers = sum(1 for l in l02 if "Mock Q1 参考答案" in l or "Mock Q2 参考答案" in l)
predict_list = sum(1 for l in l02 if "预测题清单" in l)
topics = sorted(set(m.group(1) for l in l02 for m in [re.match(r"^### 主题 ([A-I])：", l)] if m))
index_table = sum(1 for l in l02 if "考题关键词" in l)
print("02 mock_answers=%d predict_list=%d topics_A_I=%d index_table=%d"
      % (mock_answers, predict_list, len(topics), index_table))
if not (mock_answers == 0 and predict_list == 0 and len(topics) == 9 and index_table == 1):
    failures.append("02")

# ------------------------------------------------------------------ 03
t03 = read(P03)
l03 = [l[:-1] if l.endswith("\r") else l for l in t03.split("\n")]
MARKERS = ["interface UserView", "class UserPresenter", "class UserViewModel : ViewModel()",
           "sealed class UserIntent", "Who updates the UI", "FoldableViewModel"]
dup_markers = sum(t03.count(m) for m in MARKERS)
pointer_lines = sum(1 for l in l03 if "→ 见 05 §" in l)
print("03 dup_markers=%d pointer_lines%s (actual: dup_markers=%d, pointer_lines=%d)"
      % (dup_markers, ">=5" if pointer_lines >= 5 else "=%d" % pointer_lines,
         dup_markers, pointer_lines))
if not (dup_markers == 0 and pointer_lines >= 5):
    failures.append("03")

# ------------------------------------------------------------------ 05 TOC
l05 = lines_of(P05)
h = next(i for i, l in enumerate(l05) if l.startswith("## 目录"))
sep = next(i for i in range(h, len(l05)) if l05[i] == "---")
toc_lines = [l for l in l05[h + 1:sep] if l.strip()]


def ncell(l):
    return len(l.strip().strip("|").split("|"))


two_column = 1 if (
    all(l.startswith("|") for l in toc_lines)
    and all(ncell(l) == 2 for l in toc_lines)
    and any(re.match(r"^\|[-: ]+\|[-: ]+\|$", l) for l in toc_lines)
) else 0
toc_text = "\n".join(toc_lines)

i49 = next(i for i, l in enumerate(l05) if l.startswith("## 49."))
i50 = next(i for i, l in enumerate(l05) if l.startswith("## 50."))
i51 = next(i for i, l in enumerate(l05) if l.startswith("## 51."))
i53 = next(i for i, l in enumerate(l05) if l.startswith("## 53."))

q49 = []
for l in l05[i49:i50]:
    m = re.match(r'^\*\*(Q\d+) — "(.+?)"\*\*', l.strip())
    if m:
        q49.append('%s — "%s"' % (m.group(1), m.group(2)))

q50 = [c[1] for c in first_table(l05[i50:i51]) if len(c) >= 2 and re.match(r"^\d+$", c[0])]

demos = [c[1] for c in first_table(l05[i51:i53])
         if len(c) >= 5 and c[0] != "课件" and not c[0].startswith("---") and c[2] != "—"]

groups = []
for l in l05[i53:]:
    m = re.match(r"^### ([A-J])\. (.+)$", l.strip())
    if m:
        groups.append("%s. %s" % (m.group(1), m.group(2)))


def cov(items):
    return sum(1 for s in items if s in toc_text), len(items)


c49 = cov(q49)
c50 = cov(q50)
c51 = cov(demos)
cg = cov(groups)
print("05 toc two_column=%d q49=%d/%d q50=%d/%d demos51=%d/%d groups=%d/%d"
      % (two_column, c49[0], c49[1], c50[0], c50[1], c51[0], c51[1], cg[0], cg[1]))
if not (two_column == 1 and c49 == (6, 6) and c50 == (23, 23) and c51 == (12, 12) and cg == (10, 10)):
    failures.append("05-toc")

# ------------------------------------------------------------------ 05 body intact
nums = [int(m.group(1)) for l in l05 for m in [re.match(r"^## (\d+)\.", l)] if m]
headings = len(nums)
gaps = len([n for n in range(1, 54) if n not in set(nums)])

base_lines = lines_of(PBASE)
bh = next(i for i, l in enumerate(base_lines) if l.startswith("## 目录"))
bp1 = next(i for i in range(bh, len(base_lines)) if base_lines[i].startswith("# Part I —"))
sm = difflib.SequenceMatcher(None, base_lines, l05, autojunk=False)
p1_new = next(i for i in range(h, len(l05)) if l05[i].startswith("# Part I —"))
deleted_total = 0
deleted_outside = 0
added_outside = 0
for tag, i1, i2, j1, j2 in sm.get_opcodes():
    if tag in ("delete", "replace"):
        for k in range(i1, i2):
            deleted_total += 1
            if not (bh <= k < bp1):
                deleted_outside += 1
    if tag in ("insert", "replace"):
        for k in range(j1, j2):
            if not (h <= k < p1_new):
                added_outside += 1
print("05 headings=%d gaps=%d deleted_outside_toc=%d" % (headings, gaps, deleted_outside))
if not (headings == 53 and gaps == 0 and deleted_outside == 0 and added_outside == 0):
    failures.append("05-body")

print("# detail: 02 topics=%s | 03 pointers=%d | 05 toc_lines=%d | baseline_toc_range=[%d,%d) | "
      "deleted_total=%d (all inside old TOC: %s) | added_outside_toc=%d"
      % ("".join(topics), pointer_lines, len(toc_lines), bh, bp1, deleted_total,
         "yes" if deleted_outside == 0 else "NO", added_outside))

if failures:
    print("FAIL: " + ", ".join(failures))
    sys.exit(1)
print("ALL PASS")
sys.exit(0)
