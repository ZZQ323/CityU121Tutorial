# -*- coding: utf-8 -*-
"""Format check for the CS5285 computer-security framework (entries 2-13 rewritten).

Prints one summary line; exits 0 only when every gate passes.
"""
import io, os, re, sys

ROOT = "D:\\Projects\\one2oneTutorial"
TARGET = os.path.join(ROOT, "cityU", "CS5285", "QuestionTypes", "计算机安全答题框架.md")
SNAP = os.path.join(ROOT, ".qwen", "tmp", "format_snapshot", "计算机安全答题框架.md")

with io.open(TARGET, "r", encoding="utf-8") as f:
    new = f.read().split("\n")
with io.open(SNAP, "r", encoding="utf-8") as f:
    old = f.read().split("\n")

SECTIONS = [
    ("1", ["**一、考过**："]),
    ("2", ["**二、 可抄英文答案**："]),
    ("3", ["**三、为什么**："]),
    ("4", ["**四、背 or 懂**："]),
    ("5", ["**五、cheatsheet**：", "**五、cheatsheet**:"]),
]
OLD_HEADS = ["**① 考过**", "**② 可抄英文答案", "**③ 为什么**", "**④ 背 or 懂**",
             "**⑤ cheatsheet**"]
BULLET = re.compile(r"^(\s*-\s|\d+\.\s)")
LABELS = ["①考过", "一、考过", "②可抄英文答案", "二、可抄英文答案", "③为什么",
          "三、为什么", "④背or懂", "四、背or懂", "⑤cheatsheet", "五、cheatsheet"]


def norm(s):
    s = re.sub(r"\s+", "", s)
    s = "".join(ch for ch in s if ch not in "*#>-`")
    for lab in LABELS:
        s = s.replace(lab, "")
    return s


# ---------- entry ranges ----------
starts = [i for i, l in enumerate(new) if l.startswith("### 条目")]
bounds = [i for i, l in enumerate(new) if l.startswith("### 条目") or l.startswith("## ")]
entries = []
for a in starts:
    nxt = [b for b in bounds if b > a]
    entries.append((a, nxt[0] if nxt else len(new)))

nums = []
for a, b in entries:
    m = re.match(r"### 条目 (\d+)", new[a])
    nums.append(int(m.group(1)) if m else -1)

entries_ok = (len(entries) == 13 and nums == list(range(1, 14)))

old_headings = sum(1 for l in new if any(l.startswith(h) for h in OLD_HEADS))

bullet_violations = 0
sep_violations = 0
heading_violations = 0
colon_ascii_kept = 0
detail = []

for a, b in entries:
    block = new[a:b]
    idx = {}
    for key, variants in SECTIONS:
        hits = [i for i, l in enumerate(block)
                if any(l.startswith(v) for v in variants)]
        if len(hits) != 1:
            heading_violations += 1
            detail.append("entry@%d section %s hits=%d" % (a + 1, key, len(hits)))
            continue
        idx[key] = hits[0]
        if key == "5" and block[hits[0]].startswith("**五、cheatsheet**:"):
            colon_ascii_kept += 1
    if len(idx) != 5:
        continue

    order = [idx[k] for k in ("1", "2", "3", "4", "5")]
    if order != sorted(order):
        heading_violations += 1
        detail.append("entry@%d section order wrong" % (a + 1))

    seps = [i for i, l in enumerate(block) if l.strip() == "---"]
    if len(seps) != 2:
        sep_violations += 1
        detail.append("entry@%d sep count=%d" % (a + 1, len(seps)))
    else:
        if not (idx["1"] < seps[0] < idx["2"]):
            sep_violations += 1
            detail.append("entry@%d sep1 misplaced" % (a + 1))
        if not (idx["2"] < seps[1] < idx["3"]):
            sep_violations += 1
            detail.append("entry@%d sep2 misplaced" % (a + 1))

    stops = sorted(set(order + seps + [len(block)]))

    def body_of(key):
        h = idx[key]
        nxt = [s for s in stops if s > h]
        end = nxt[0] if nxt else len(block)
        body = block[h + 1:end]
        while body and not body[-1].strip():
            body.pop()
        return body

    for key in ("1", "2", "5"):
        for l in body_of(key):
            if not l.strip():
                continue
            if not BULLET.match(l):
                bullet_violations += 1
                detail.append("entry@%d sec%s not-bullet: %r" % (a + 1, key, l[:60]))

    b3 = [l for l in body_of("3") if l.strip()]
    if b3 and not all(BULLET.match(l) for l in b3) and len(b3) < 2:
        bullet_violations += 1
        detail.append("entry@%d sec3 single plain line" % (a + 1))

    l4 = block[idx["4"]]
    if not l4[len("**四、背 or 懂**：")].strip():
        bullet_violations += 1
        detail.append("entry@%d sec4 not inline" % (a + 1))

content_identical = 1 if norm("\n".join(old)) == norm("\n".join(new)) else 0
if not content_identical:
    a, b = norm("\n".join(old)), norm("\n".join(new))
    k = 0
    while k < min(len(a), len(b)) and a[k] == b[k]:
        k += 1
    detail.append("content diff at %d: old=%r new=%r" % (k, a[k:k + 60], b[k:k + 60]))


def slice_between(lines, start_prefix, end_prefix):
    s = next(i for i, l in enumerate(lines) if l.startswith(start_prefix))
    e = next((i for i, l in enumerate(lines) if i > s and l.startswith(end_prefix)),
             len(lines))
    return "\n".join(lines[s:e])


entry1_identical = 1 if (slice_between(old, "### 条目 1", "### 条目 2")
                          == slice_between(new, "### 条目 1", "### 条目 2")) else 0
tail_identical = 1 if (slice_between(old, "## cheatsheet 汇总", "\x00never")
                       == slice_between(new, "## cheatsheet 汇总", "\x00never")) else 0

max_line_len = max(len(l) for l in new)

ok = (entries_ok and old_headings == 0 and bullet_violations == 0
      and sep_violations == 0 and heading_violations == 0
      and content_identical == 1 and entry1_identical == 1 and tail_identical == 1)

print("entries=%d old_headings=%d bullet_violations=%d sep_violations=%d "
      "content_identical=%d max_line_len=%d heading_violations=%d "
      "entry1_identical=%d tail_identical=%d colon_ascii_kept=%d"
      % (len(entries), old_headings, bullet_violations, sep_violations,
         content_identical, max_line_len, heading_violations,
         entry1_identical, tail_identical, colon_ascii_kept))
for d in detail[:25]:
    print("  DETAIL %s" % d)

sys.exit(0 if ok else 1)
