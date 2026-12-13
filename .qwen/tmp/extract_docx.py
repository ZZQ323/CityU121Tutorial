import zipfile, re, html, glob, io, sys
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
base = r"D:\Projects\one2oneTutorial\cityU\EE5415"
out_dir = r"D:\Projects\one2oneTutorial\.qwen\tmp"
files = sorted(glob.glob(base + r"\*理论复习提纲*.docx"))
for i, f in enumerate(files, 1):
    with zipfile.ZipFile(f) as z:
        xml = z.read("word/document.xml").decode("utf-8")
    xml = xml.replace("</w:p>", "\n").replace("</w:tc>", " | ")
    text = re.sub(r"<[^>]+>", "", xml)
    text = html.unescape(text)
    text = re.sub(r"\n{3,}", "\n\n", text).strip()
    out = out_dir + "\\docx%d_extracted.txt" % i
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(text)
    print("%s -> %s (%d chars)" % (f, out, len(text)))
