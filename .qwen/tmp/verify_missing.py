# -*- coding: utf-8 -*-
import io, os, re

base = r"D:\Projects\one2oneTutorial\cityU\CS5285\QuestionTypes"
files = [
    "认证协议答题框架.md",
    "块模式答题框架.md",
    "网络协议安全答题框架.md",
    "计算机安全答题框架.md",
    "密钥管理答题框架.md",
    "无线与计算扫尾答题框架.md",
]

anchors = [
    ("①", "**\u2460 \u8003\u8fc7**"),
    ("②", "**\u2461 \u53ef\u6284\u82f1\u6587\u7b54\u6848**"),
    ("③", "**\u2462 \u4e3a\u4ec0\u4e48**"),
    ("④", "**\u2463 \u80cc or \u61c2"),
    ("⑤", "**\u2464 cheatsheet**"),
]

out = io.StringIO()
w = out.write

for fn in files:
    p = os.path.join(base, fn)
    with io.open(p, "r", encoding="utf-8") as f:
        lines = f.read().split("\n")

    # entry boundaries
    idx = [i for i, l in enumerate(lines) if l.startswith("### \u6761\u76ee")]
    idx.append(len(lines))

    w("=" * 72 + "\nFILE: %s\n" % fn)
    for k in range(len(idx) - 1):
        a, b = idx[k], idx[k + 1]
        head = lines[a].strip()
        block = lines[a:b]
        miss = []
        for tag, pref in anchors:
            if not any(l.startswith(pref) for l in block):
                miss.append(tag)
        if miss:
            w("  [MISSING %s] %s\n" % ("".join(miss), head[:80]))
            for tag, pref in anchors:
                if tag in miss:
                    # show candidate lines that mention the section keyword
                    key = {"\u2460": "\u8003\u8fc7", "\u2461": "\u53ef\u6284\u82f1\u6587\u7b54\u6848",
                           "\u2462": "\u4e3a\u4ec0\u4e48", "\u2463": "\u80cc or \u61c2",
                           "\u2464": "cheatsheet"}[tag]
                    for j, l in enumerate(block):
                        if key in l:
                            w("      cand L%d: %r\n" % (a + j + 1, l[:120]))
    w("  entries=%d\n" % (len(idx) - 1))

with io.open(r"D:\Projects\one2oneTutorial\.qwen\tmp\verify_missing.txt",
             "w", encoding="utf-8") as f:
    f.write(out.getvalue())
print("ok")
