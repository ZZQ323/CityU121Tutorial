# -*- coding: utf-8 -*-
import io, os, sys

base = r"D:\Projects\one2oneTutorial\cityU\CS5285\QuestionTypes"
files = [
    "认证协议答题框架.md",
    "块模式答题框架.md",
    "网络协议安全答题框架.md",
    "计算机安全答题框架.md",
    "密钥管理答题框架.md",
    "无线与计算扫尾答题框架.md",
]

out = io.StringIO()
w = out.write

totals = {"entry": 0, "s1": 0, "s2": 0, "s3": 0, "s4": 0, "s5": 0,
          "kaoguo": 0, "henkeneng": 0}

for fn in files:
    p = os.path.join(base, fn)
    if not os.path.exists(p):
        w("MISSING FILE: %s\n" % fn)
        continue
    with io.open(p, "r", encoding="utf-8") as f:
        lines = f.read().split("\n")

    entry = [i for i, l in enumerate(lines, 1) if l.startswith("### 条目")]
    s1 = [i for i, l in enumerate(lines, 1) if l.startswith("**① 考过**")]
    s2 = [i for i, l in enumerate(lines, 1) if l.startswith("**② 可抄英文答案**")]
    s3 = [i for i, l in enumerate(lines, 1) if l.startswith("**③ 为什么**")]
    s4 = [i for i, l in enumerate(lines, 1) if l.startswith("**④ 背 or 懂")]
    s5 = [i for i, l in enumerate(lines, 1) if l.startswith("**⑤ cheatsheet**")]

    kg = [i for i in s1 if "【考过】" in lines[i - 1]]
    hkn = [i for i in s1 if "【很可能考】" in lines[i - 1]]
    kg_noquote = [i for i in kg
                  if ('"' not in lines[i - 1]) and ("\u201c" not in lines[i - 1])]

    cheat = sum(1 for l in lines if "cheatsheet 汇总" in l)
    cover = sum(1 for l in lines if "真题覆盖" in l)
    oldmap = sum(1 for l in lines if l.startswith("## 旧版条目对照"))

    w("=" * 70 + "\n")
    w("FILE: %s   (lines=%d)\n" % (fn, len(lines)))
    w("  条目=%d ①=%d ②=%d ③=%d ④=%d ⑤=%d\n"
      % (len(entry), len(s1), len(s2), len(s3), len(s4), len(s5)))
    w("  【考过】=%d 【很可能考】=%d  合计=%d (应为条目数)\n"
      % (len(kg), len(hkn), len(kg) + len(hkn)))
    w("  考过①缺题干引文行数=%d  %s\n" % (len(kg_noquote), kg_noquote))
    if kg and hkn:
        w("  排序: max(考过行)=%d  min(很可能考行)=%d  ok=%s\n"
          % (max(kg), min(hkn), max(kg) < min(hkn)))
    else:
        w("  排序: 考过max=%s 很可能考min=%s (无很可能考条目则不比较)\n"
          % (max(kg) if kg else "-", min(hkn) if hkn else "-"))
    w("  cheatsheet 汇总=%d  真题覆盖=%d  ## 旧版条目对照=%d\n"
      % (cheat, cover, oldmap))

    totals["entry"] += len(entry)
    totals["s1"] += len(s1)
    totals["s2"] += len(s2)
    totals["s3"] += len(s3)
    totals["s4"] += len(s4)
    totals["s5"] += len(s5)
    totals["kaoguo"] += len(kg)
    totals["henkeneng"] += len(hkn)

w("=" * 70 + "\n")
w("TOTAL: 条目=%d ①=%d ②=%d ③=%d ④=%d ⑤=%d 考过=%d 很可能考=%d\n"
  % (totals["entry"], totals["s1"], totals["s2"], totals["s3"],
     totals["s4"], totals["s5"], totals["kaoguo"], totals["henkeneng"]))

# 批⑥ 8 条回补的①段
p6 = os.path.join(base, "无线与计算扫尾答题框架.md")
with io.open(p6, "r", encoding="utf-8") as f:
    l6 = f.read().split("\n")
w("\n" + "=" * 70 + "\n")
w("批⑥ ①段全部行 (行号: 内容前 110 字)\n")
for i, l in enumerate(l6, 1):
    if l.startswith("**① 考过**"):
        w("  L%-4d %s\n" % (i, l[:110].replace("\n", " ")))

with io.open(r"D:\Projects\one2oneTutorial\.qwen\tmp\verify_report.txt",
             "w", encoding="utf-8") as f:
    f.write(out.getvalue())

print("report written")
