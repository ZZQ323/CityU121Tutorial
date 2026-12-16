# -*- coding: utf-8 -*-
"""Dump paragraph text of a .docx (word/document.xml) to a UTF-8 txt. Usage: python extract_docx_text.py <docx> <out.txt>"""
import re
import sys
import zipfile

sys.stdout.reconfigure(encoding="utf-8")
src, out = sys.argv[1], sys.argv[2]
with zipfile.ZipFile(src) as z:
    xml = z.read("word/document.xml").decode("utf-8")
paras = re.findall(r"<w:p[ >].*?</w:p>", xml, flags=re.S)
lines = []
for p in paras:
    t = "".join(re.findall(r"<w:t[^>]*>(.*?)</w:t>", p, flags=re.S))
    t = t.replace("&lt;", "<").replace("&gt;", ">").replace("&amp;", "&").replace("&quot;", '"')
    if t.strip():
        lines.append(t.strip())
with open(out, "w", encoding="utf-8") as f:
    f.write("\n".join(lines))
print("PARAS=%d CHARS=%d -> %s" % (len(lines), sum(len(x) for x in lines), out))
