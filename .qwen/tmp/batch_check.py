# -*- coding: utf-8 -*-
"""Verify the five reformatted CS5285 framework files against their snapshots.

Gates (per file):
  * entries present, numbered 1..N consecutively
  * each of the five Chinese section labels appears exactly once per entry,
    in order 一 二 三 四 五
  * no old circled-number headings survive
  * section 1 / 2 / 5 bodies are bullet or numbered lines
  * section 3 body is bullets or at least two lines
  * section 4 is a single inline line
  * a '---' separator sits between 1|2 and between 2|3
  * content identical to the snapshot after normalisation
  * the tail (cheatsheet 汇总 / 旧版对照 / 真题覆盖表 / 冷门行) is byte-identical
"""
import io, os, re, sys

ROOT = "D:\\Projects\\one2oneTutorial"
QD = os.path.join(ROOT, "cityU", "CS5285", "QuestionTypes")
SNAP = os.path.join(ROOT, ".qwen", "tmp", "format_snapshot")

FILES = ["认证协议答题框架.md", "块模式答题框架.md", "网络协议安全答题框架.md",
         "密钥管理答题框架.md", "无线与计算扫尾答题框架.md"]

SEC = ["一、考过", "二、 可抄英文答案", "三、为什么", "四、背 or 懂", "五、cheatsheet"]
OLD = ["① 考过", "② 可抄英文答案", "③ 为什么", "④ 背 or 懂", "⑤ cheatsheet"]
NEW_RE = re.compile(r'^\*\*(' + "|".join(re.escape(s) for s in SEC) + r')[^：:]*\*\*[：:]')
BULLET = re.compile(r"^(\s*-\s|\s*\d+\.\s|\s*\|)")

LABELS = ["①考过", "一、考过", "②可抄英文答案", "二、可抄英文答案", "③为什么", "三、为什么",
          "④背or懂", "四、背or懂", "④背/懂", "四、背/懂", "⑤cheatsheet", "五、cheatsheet"]


def norm(s):
    s = re.sub(r"\s+", "", s)
    s = "".join(ch for ch in s if ch not in "*#>-`")
    for lab in LABELS:
        s = s.replace(lab, "")
    return s


def check(path, snap_path, label):
    new = io.open(path, encoding="utf-8").read()
    old = io.open(snap_path, encoding="utf-8").read()
    nl = new.split("\n")
    ol = old.split("\n")
    detail = []

    starts = [i for i, l in enumerate(nl) if l.startswith("### 条目")]
    nums = []
    for i in starts:
        m = re.match(r"### 条目 (\d+)", nl[i])
        nums.append(int(m.group(1)) if m else -1)
    entries_ok = bool(starts) and nums == list(range(1, len(starts) + 1))

    old_headings = sum(1 for l in nl if any(l.startswith("**" + o) for o in OLD))

    bullet_violations = 0
    sep_violations = 0
    heading_violations = 0
    in_fence = False
    for k, s in enumerate(starts):
        e = starts[k + 1] if k + 1 < len(starts) else len(nl)
        # stop at the next '## ' heading
        for j in range(s + 1, e):
            if nl[j].startswith("## "):
                e = j
                break
        block = nl[s:e]
        heads = [(i, NEW_RE.match(l).group(1)) for i, l in enumerate(block)
                 if NEW_RE.match(l)]
        names = [h[1] for h in heads]
        if names != SEC:
            heading_violations += 1
            detail.append("entry@%d headings=%s" % (s + 1, names))
            continue
        idx = [h[0] for h in heads]
        seps = [i for i, l in enumerate(block) if l.strip() == "---"]
        if len(seps) != 2:
            sep_violations += 1
            detail.append("entry@%d sep count=%d" % (s + 1, len(seps)))
        else:
            if not (idx[0] < seps[0] < idx[1]):
                sep_violations += 1
                detail.append("entry@%d sep1 misplaced" % (s + 1))
            if not (idx[1] < seps[1] < idx[2]):
                sep_violations += 1
                detail.append("entry@%d sep2 misplaced" % (s + 1))
        stops = sorted(set(idx + seps + [len(block)]))

        def body_of(a, b):
            out = []
            for l in block[a + 1:b]:
                if l.strip() == "```":
                    in_f = not in_fence
                out.append(l)
            return out

        in_fence = False
        for sec_i in (0, 1, 4):
            a, b = idx[sec_i], stops[stops.index(idx[sec_i]) + 1] \
                if idx[sec_i] in stops and stops.index(idx[sec_i]) + 1 < len(stops) else len(block)
            lines = body_of(a, b)
            fence = False
            for l in lines:
                if l.strip() == "```":
                    fence = not fence
                    continue
                if fence:
                    continue
                if not l.strip():
                    continue
                if not BULLET.match(l):
                    bullet_violations += 1
                    detail.append("entry@%d sec%d not-bullet: %r"
                                  % (s + 1, sec_i + 1, l[:60]))
        # section 3
        a3, b3 = idx[2], stops[stops.index(idx[2]) + 1] \
            if idx[2] in stops and stops.index(idx[2]) + 1 < len(stops) else len(block)
        l3 = [l for l in body_of(a3, b3) if l.strip()]
        if l3 and len(l3) < 2 and not all(BULLET.match(l) for l in l3):
            bullet_violations += 1
            detail.append("entry@%d sec3 single plain line" % (s + 1))
        # section 4 inline
        l4 = block[idx[3]]
        if not l4[len("**四、背 or 懂**"):].strip():
            bullet_violations += 1
            detail.append("entry@%d sec4 not inline" % (s + 1))

    content_identical = 1 if norm(old) == norm(new) else 0
    if not content_identical:
        a, b = norm(old), norm(new)
        k = 0
        while k < min(len(a), len(b)) and a[k] == b[k]:
            k += 1
        detail.append("content diff at %d: old=%r new=%r" % (k, a[k:k + 60], b[k:k + 60]))

    tail_i = next(i for i, l in enumerate(nl) if l.startswith("## cheatsheet 汇总"))
    old_tail_i = next(i for i, l in enumerate(ol) if l.startswith("## cheatsheet 汇总"))
    tail_ok = 1 if nl[tail_i:] == ol[old_tail_i:] else 0
    if not tail_ok:
        detail.append("tail differs")

    max_line = max(len(l) for l in nl)
    ok = (entries_ok and old_headings == 0 and bullet_violations == 0
          and sep_violations == 0 and heading_violations == 0
          and content_identical == 1 and tail_ok == 1)

    print("%s %-24s entries=%d old_headings=%d bullet_violations=%d sep_violations=%d "
          "heading_violations=%d content_identical=%d tail_identical=%d max_line_len=%d"
          % ("PASS" if ok else "FAIL", label, len(starts), old_headings, bullet_violations,
             sep_violations, heading_violations, content_identical, tail_ok, max_line))
    for d in detail[:20]:
        print("   DETAIL %s" % d)
    return ok


if __name__ == "__main__":
    src = sys.argv[1] if len(sys.argv) > 1 else QD
    allok = True
    for name in FILES:
        allok &= check(os.path.join(src, name), os.path.join(SNAP, name), name)
    print("ALL_OK=%d" % int(allok))
    sys.exit(0 if allok else 1)
