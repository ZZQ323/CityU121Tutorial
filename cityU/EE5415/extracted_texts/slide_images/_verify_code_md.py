import os, re

root = r"D:\Projects\one2oneTutorial\cityU\EE5415\期末考试\slide_images"
qa = r"D:\Projects\one2oneTutorial\cityU\EE5415\期末考试\05_考点问答全集.md"

print("=== 1. code 图 vs 转写条目 ===")
tot_img = tot_ent = 0
for d in sorted(os.listdir(root)):
    c = os.path.join(root, d, "code")
    if not os.path.isdir(c):
        continue
    pngs = [f for f in os.listdir(c) if f.lower().endswith(".png")]
    md = os.path.join(c, "_code.md")
    ents = 0
    if os.path.exists(md):
        with open(md, encoding="utf-8") as fh:
            ents = len(re.findall(r"^## \d+\. ", fh.read(), re.M))
    tot_img += len(pngs)
    tot_ent += ents
    flag = "OK " if ents == len(pngs) else "!! "
    print(f"{flag}{d}: png={len(pngs)} entries={ents}")
print(f"TOTAL png={tot_img} entries={tot_ent}")

print("\n=== 2. 转写文件位置（应与图片同目录）===")
for d in sorted(os.listdir(root)):
    c = os.path.join(root, d, "code")
    if os.path.isdir(c):
        md = os.path.join(c, "_code.md")
        print(("OK  " if os.path.exists(md) else "!!  ") + os.path.relpath(md, root))

print("\n=== 3. 05 结构 ===")
with open(qa, encoding="utf-8") as fh:
    text = fh.read()
lines = text.splitlines()
heads = [(i + 1, l) for i, l in enumerate(lines) if l.startswith("## ")]
nums = [int(m.group(1)) for _, l in heads if (m := re.match(r"## (\d+)\.", l))]
print("sections:", len(nums), "range:", min(nums), "-", max(nums))
missing = [n for n in range(1, 54) if n not in nums]
print("missing 1..53:", missing)
fence = chr(96) * 3
print("kotlin fences:", sum(1 for l in lines if l.strip() == fence + "kotlin"))
print("java fences:", sum(1 for l in lines if l.strip() == fence + "java"))
print("xml fences:", sum(1 for l in lines if l.strip() == fence + "xml"))
print("Part IX heading:", any(l.startswith("# Part IX") for l in lines))
print("TOC Part IX:", "Part IX 考法-代码合体索引" in text)
print("§52/§53 present:", "## 52." in text, "## 53." in text)
print("groups A-J:", [g for g in "ABCDEFGHIJ" if f"### {g}." in text])
print("total lines:", len(lines))
