import html
import re
import zipfile

SRC = r"D:\Projects\one2oneTutorial\cityU\CS5285\cheatSheet\对照\5285cheatsheet.docx"
DST = r"D:\Projects\one2oneTutorial\.qwen\tmp\cmp_ref4.txt"

with zipfile.ZipFile(SRC) as z:
    xml = z.read("word/document.xml").decode("utf-8")

paras = re.findall(r"<w:p[ >].*?</w:p>", xml, flags=re.S)
lines = []
for p in paras:
    p = re.sub(r"<w:tab/>", "\t", p)
    p = re.sub(r"<w:br[^>]*/>", "\n", p)
    texts = re.findall(r"<w:t(?: [^>]*)?>(.*?)</w:t>", p, flags=re.S)
    lines.append("".join(html.unescape(t) for t in texts))

text = "\n".join(lines)
with open(DST, "w", encoding="utf-8") as f:
    f.write(text)
print("DOCX_PARAS", len(paras), "CHARS", len(text))
