# -*- coding: utf-8 -*-
"""Scan the previews for formatting anomalies that the structural gates miss."""
import io, os, re

PREV = os.path.join("D:\\Projects\\one2oneTutorial", "cityU", "CS5285", "QuestionTypes")
FILES = ["认证协议答题框架.md", "块模式答题框架.md", "网络协议安全答题框架.md",
         "密钥管理答题框架.md", "无线与计算扫尾答题框架.md"]

for name in FILES:
    ls = io.open(os.path.join(PREV, name), encoding="utf-8").read().split("\n")
    print("=" * 74)
    print(name)
    for i, l in enumerate(ls):
        if re.match(r"^\s*-\s+-\s", l):
            print("  DOUBLE-BULLET %d: %s" % (i + 1, l[:80]))
        if re.match(r"^\s*-\s*$", l):
            print("  EMPTY-BULLET %d" % (i + 1))
        if l.rstrip() != l and l.strip():
            print("  TRAILING-WS %d: %r" % (i + 1, l[-20:]))
        if "\t" in l:
            print("  TAB %d" % (i + 1))
        if re.search(r"\*\*[①②③④⑤]", l):
            print("  OLD-MARKER-IN-TEXT %d: %s" % (i + 1, l[:80]))
        if re.match(r"^\*\*[一二三四五]、", l) and not re.match(
                r"^\*\*[一二三四五]、[^：:]*\*\*[：:]", l):
            print("  HEAD-NO-COLON %d: %s" % (i + 1, l[:70]))
        if l.startswith("**四、背 or 懂**") and l.strip() == "**四、背 or 懂**：":
            print("  SEC4-EMPTY %d" % (i + 1))
        if l.strip() == "---" and i + 1 < len(ls) and ls[i + 1].strip() == "---":
            print("  DOUBLE-SEP %d" % (i + 1))
        if "  - " in l and l.strip().startswith("- ") and l.count("  - ") > 0:
            pass
    # indentation sanity: a deeper bullet must follow a shallower one
    prev_indent = 0
    for i, l in enumerate(ls):
        m = re.match(r"^(\s*)- ", l)
        if m:
            ind = len(m.group(1))
            if ind > prev_indent + 2:
                print("  INDENT-JUMP %d: %r (prev indent %d)" % (i + 1, l[:60], prev_indent))
            prev_indent = ind
        elif l.strip() == "":
            prev_indent = 0
        elif l.startswith("```"):
            prev_indent = 0
    print("  scanned %d lines" % len(ls))
