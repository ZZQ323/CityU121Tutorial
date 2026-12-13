# -*- coding: utf-8 -*-
"""Strict independent content check.

Unlike batch_check.py (which strips markdown decoration), this one compares
the raw text after:
  * removing all whitespace
  * removing the bullet markers this transform added ('- ' at line start)
  * mapping the five old section labels to their new Chinese labels
  * mapping '**' emphasis markers away
and additionally verifies that the ONLY differences are the section labels,
the legend line, and the bullet/emphasis markers -- i.e. every other character
of every answer survives unchanged.
"""
import io, os, re, sys

ROOT = "D:\\Projects\\one2oneTutorial"
QD = os.path.join(ROOT, "cityU", "CS5285", "QuestionTypes")
SNAP = os.path.join(ROOT, ".qwen", "tmp", "format_snapshot")

FILES = ["认证协议答题框架.md", "块模式答题框架.md", "网络协议安全答题框架.md",
         "密钥管理答题框架.md", "无线与计算扫尾答题框架.md"]

LABEL_MAP = [
    ("① 考过", "一、考过"),
    ("② 可抄英文答案", "二、 可抄英文答案"),
    ("③ 为什么", "三、为什么"),
    ("④ 背 or 懂", "四、背 or 懂"),
    ("④ 背/懂", "四、背 or 懂"),
    ("⑤ cheatsheet", "五、cheatsheet"),
]

# the legend line is prose that names the five sections; it is rewritten too
LEGEND_PAIRS = [
    ("每条五段：① 考过 = 出处+题干照抄（审题关键词加粗）→ ② 可抄英文答案 → ③ 为什么 → ④ 背 or 懂 → ⑤ cheatsheet 行。",
     "每条五段：一、考过 = 出处+题干照抄（审题关键词加粗）→ 二、 可抄英文答案 → 三、为什么 → 四、背 or 懂 → 五、cheatsheet 行。"),
    ("**① 考过**：真题出处，原句优先照录｜**② 可抄英文答案**：考场直接抄｜**③ 为什么**：懂了就不用背｜**④ 背/懂**：这条怎么处理｜**⑤ cheatsheet**：英文摘录行，直接誊。",
     "**一、考过**：真题出处，原句优先照录｜**二、 可抄英文答案**：考场直接抄｜**三、为什么**：懂了就不用背｜**四、背 or 懂**：这条怎么处理｜**五、cheatsheet**：英文摘录行，直接誊。"),
]


def prep(text):
    for a, b in LEGEND_PAIRS:
        text = text.replace(a, b)
    for a, b in LABEL_MAP:
        text = text.replace(a, b)
    out = []
    for line in text.split("\n"):
        s = line.lstrip()
        if s.strip() == "---":
            continue                      # the separators this transform added
        while s.startswith("- "):
            s = s[2:].lstrip()
        out.append(s)
    t = "\n".join(out)
    t = t.replace("**", "")
    t = re.sub(r"[`*]", "", t)
    t = re.sub(r"\s+", "", t)
    return t


if __name__ == "__main__":
    ok_all = True
    for name in FILES:
        old = io.open(os.path.join(SNAP, name), encoding="utf-8").read()
        new = io.open(os.path.join(QD, name), encoding="utf-8").read()
        a, b = prep(old), prep(new)
        same = (a == b)
        ok_all &= same
        print("%s %-24s strict_content_identical=%d  chars=%d" %
              ("PASS" if same else "FAIL", name, int(same), len(b)))
        if not same:
            k = 0
            while k < min(len(a), len(b)) and a[k] == b[k]:
                k += 1
            print("   first diff at %d\n     old=%r\n     new=%r"
                  % (k, a[max(0, k - 40):k + 60], b[max(0, k - 40):k + 60]))

    print("STRICT_ALL_OK=%d" % int(ok_all))
    sys.exit(0 if ok_all else 1)
