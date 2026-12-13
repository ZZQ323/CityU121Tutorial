import glob, os, io

SRC = r"D:\Projects\one2oneTutorial\cityU\EE5415\extracted_texts"
OUT = r"D:\Projects\one2oneTutorial\.qwen\tmp\ee5415_page_map.txt"

lines = []
for path in sorted(glob.glob(os.path.join(SRC, "*.txt"))):
    name = os.path.basename(path)
    with io.open(path, "r", encoding="utf-8", errors="replace") as f:
        content = f.read()
    pages = content.split("\f")
    lines.append("### %s  (%d pages)" % (name, len(pages)))
    for i, page in enumerate(pages, start=1):
        # first non-empty line, cleaned
        first = ""
        for ln in page.splitlines():
            ln = ln.strip()
            if ln and len(ln) > 1 and not set(ln) <= set("-=_ "):
                first = ln[:90]
                break
        if first:
            lines.append("p%-3d %s" % (i, first))
    lines.append("")

with io.open(OUT, "w", encoding="utf-8") as f:
    f.write("\n".join(lines))
print("written", OUT)
