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

A_ENTRY = "### \u6761\u76ee"
A_S2 = "**\u2461 \u53ef\u6284\u82f1\u6587\u7b54\u6848"          # prefix only (objective anchor)
A_S3 = "**\u2462 \u4e3a\u4ec0\u4e48**"
A_S4 = "**\u2463 \u80cc or \u61c2**"
A_S5 = "**\u2464 cheatsheet**"
A_S1 = "**\u2460 \u8003\u8fc7**"

out = io.StringIO()
w = out.write

for fn in files:
    p = os.path.join(base, fn)
    with io.open(p, "r", encoding="utf-8") as f:
        lines = f.read().split("\n")

    n_entry = sum(1 for l in lines if l.startswith(A_ENTRY))
    n2 = sum(1 for l in lines if l.startswith(A_S2))
    n3 = sum(1 for l in lines if l.startswith(A_S3))
    n4 = sum(1 for l in lines if l.startswith(A_S4))
    n5 = sum(1 for l in lines if l.startswith(A_S5))
    n1 = sum(1 for l in lines if l.startswith(A_S1))

    kg = [i for i, l in enumerate(lines, 1)
          if l.startswith(A_S1 + "\uff1a\u3010\u8003\u8fc7\u3011")]
    hkn = [i for i, l in enumerate(lines, 1)
           if l.startswith(A_S1 + "\uff1a\u3010\u5f88\u53ef\u80fd\u8003\u3011")]
    bad = [i for i in kg if '"' not in lines[i - 1]]

    w("%s\n" % fn)
    w("  D1 counts: 条目=%d ②=%d ③=%d ④=%d ⑤=%d (①=%d) equal=%s\n"
      % (n_entry, n2, n3, n4, n5, n1, n_entry == n2 == n3 == n4 == n5))
    w("  D1 tags: 【考过】=%d 【很可能考】=%d sum=%d ==条目:%s\n"
      % (len(kg), len(hkn), len(kg) + len(hkn),
         len(kg) + len(hkn) == n_entry))
    w("  D2 zero-match(考过①无引文)=%d %s\n" % (len(bad), bad))
    w("  D2 order: 考过max=%s 很可能考min=%s ok=%s\n"
      % (max(kg) if kg else "-", min(hkn) if hkn else "-",
         (max(kg) < min(hkn)) if (kg and hkn) else "n/a"))
    w("  D3: cheatsheet汇总=%d 对照=%d 真题覆盖=%d\n"
      % (sum(1 for l in lines if "cheatsheet \u6c47\u603b" in l),
         sum(1 for l in lines if "\u5bf9\u7167" in l),
         sum(1 for l in lines if "\u771f\u9898\u8986\u76d6" in l)))

# D4: batch6 entries 5/8/9/10/12/13/14/19 full ① lines
p6 = os.path.join(base, "无线与计算扫尾答题框架.md")
with io.open(p6, "r", encoding="utf-8") as f:
    l6 = f.read().split("\n")
idx = [i for i, l in enumerate(l6) if l.startswith(A_ENTRY)]
idx.append(len(l6))
w("\nD4 batch6 entries 5/8/9/10/12/13/14/19:\n")
for k in range(len(idx) - 1):
    a, b = idx[k], idx[k + 1]
    head = l6[a]
    m = re.match(r"### \u6761\u76ee (\d+)", head)
    if not m:
        continue
    num = int(m.group(1))
    if num not in (5, 8, 9, 10, 12, 13, 14, 19):
        continue
    s1line = ""
    for l in l6[a:b]:
        if l.startswith(A_S1):
            s1line = l
            break
    has_quote = ('"' in s1line) or ("\u201c" in s1line)
    has_bold = "**" in s1line[s1line.find("\u2014") if "\u2014" in s1line else 0:]
    w("  [条目 %d] L%d heading=%s\n" % (num, a + 1, head.strip()))
    w("     quote=%s bold_in_quote=%s\n" % (has_quote, has_bold))
    w("     %s\n" % s1line)

with io.open(r"D:\Projects\one2oneTutorial\.qwen\tmp\final_check.txt",
             "w", encoding="utf-8") as fo:
    fo.write(out.getvalue())
print("ok")
