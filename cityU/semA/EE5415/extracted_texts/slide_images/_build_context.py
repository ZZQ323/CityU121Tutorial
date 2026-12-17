import os, re

root = r"D:\Projects\one2oneTutorial\cityU\EE5415\期末考试\slide_images"
texts = r"D:\Projects\one2oneTutorial\cityU\EE5415\extracted_texts"
out = os.path.join(root, "_code_context.md")

lines = ["# code 图 → 所属 slide 文本上下文", "",
         "> 由 `_build_context.py` 生成：每张 code 图的页码 → 该页 pdftotext 文本前若干非空行。", ""]

for d in sorted(os.listdir(root)):
    c = os.path.join(root, d, "code")
    if not os.path.isdir(c) or not os.listdir(c):
        continue
    base = d.replace("【no need】", "")
    txt = os.path.join(texts, base + ".txt")
    pages = []
    if os.path.exists(txt):
        with open(txt, encoding="utf-8", errors="replace") as fh:
            raw = fh.read()
        pages = raw.split("\x0c")
    lines.append(f"## {d}  (text={base}.txt, pages={len(pages)})")
    lines.append("")
    for f in sorted(os.listdir(c)):
        m = re.match(r".*-(\d{3})-(\d{3})\.png$", f)
        if not m:
            lines.append(f"- `{f}`  (自定义文件名，无页码)")
            continue
        pg = int(m.group(1))
        ctx = []
        if 1 <= pg <= len(pages):
            ctx = [l.strip() for l in pages[pg - 1].splitlines() if l.strip()][:8]
        lines.append(f"- `{f}` page={pg}")
        for cl in ctx:
            lines.append(f"    | {cl}")
    lines.append("")

with open(out, "w", encoding="utf-8") as fh:
    fh.write("\n".join(lines))
print("wrote", out, len(lines), "lines")
