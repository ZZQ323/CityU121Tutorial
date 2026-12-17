import os, re

root = r"D:\Projects\one2oneTutorial\cityU\EE5415\期末考试\slide_images"
qa = r"D:\Projects\one2oneTutorial\cityU\EE5415\期末考试\05_考点问答全集.md"
F = chr(96) * 3

print("=== A. 05 围栏精确统计（区分开/合）===")
with open(qa, encoding="utf-8") as fh:
    lines = fh.read().splitlines()
opening = []
closing = 0
for i, l in enumerate(lines, 1):
    s = l.strip()
    if s.startswith(F) and len(s) > 3:
        opening.append((i, s[3:]))
    elif s == F:
        closing += 1
print("opening fences by lang:", {})
from collections import Counter
c = Counter(lang for _, lang in opening)
print(dict(c), "opening total =", len(opening), "| closing total =", closing)
print("blocks (opening) list:")
for ln, lang in opening:
    print(f"  line {ln:4d} ```{lang}")
print("\n=== B. §52 索引表行数 ===")
i52 = next(i for i, l in enumerate(lines) if l.startswith("## 52."))
rows = []
for l in lines[i52:]:
    if l.startswith("| §"):
        rows.append(l)
    elif rows and not l.startswith("|"):
        break
print("index rows =", len(rows))
for r in rows:
    print("  ", r)

print("\n=== C. TOC / Part IX / 页脚 ===")
for i, l in enumerate(lines, 1):
    if "Part IX" in l or l.startswith("## 52.") or l.startswith("## 53."):
        print(f"  line {i}: {l}")
print("--- last 3 lines ---")
for i, l in enumerate(lines[-3:], len(lines) - 2):
    print(f"  line {i}: {l}")

print("\n=== D. 每个 _code.md 的结构标记 ===")
for d in sorted(os.listdir(root)):
    c2 = os.path.join(root, d, "code")
    md = os.path.join(c2, "_code.md")
    if not os.path.isfile(md):
        continue
    t = open(md, encoding="utf-8").read()
    ent = len(re.findall(r"^## \d+\. ", t, re.M))
    ops = Counter(x[3:] for x in re.findall(r"^```(\w*)", t, re.M) if x)
    print(f"{d}: entries={ent} fences={dict(ops)} "
          f"slide要点={t.count('slide 要点')} 考点价值={t.count('考点价值')} "
          f"填空点={t.count('填空点')} Java对照={t.count('Java 对照')} "
          f"OCR声明={'未使用 OCR' in t}")

print("\n=== E. 课件不一致条目（⚠️ 行）===")
for d in sorted(os.listdir(root)):
    md = os.path.join(root, d, "code", "_code.md")
    if not os.path.isfile(md):
        continue
    for i, l in enumerate(open(md, encoding="utf-8").read().splitlines(), 1):
        if "⚠️" in l:
            print(f"  {d}/_code.md:{i}: {l.strip()[:200]}")
