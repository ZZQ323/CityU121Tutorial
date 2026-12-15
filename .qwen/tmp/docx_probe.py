import zipfile, re, html, io, sys, os
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

targets = [
    r"D:\Projects\one2oneTutorial\cityU\CS5285\cheatSheet\5285cheatsheet.docx",
    r"D:\Projects\one2oneTutorial\cityU\CS5285\final\网络安全课程复习答疑与期末考纲说明-AI纪要.docx",
]
for t in targets:
    print("=" * 70)
    print(t)
    if not os.path.exists(t):
        print("  MISSING")
        continue
    with zipfile.ZipFile(t) as z:
        xml = z.read("word/document.xml").decode("utf-8")
        try:
            styles = z.read("word/styles.xml").decode("utf-8")
        except KeyError:
            styles = ""
    # font sizes: w:sz is half-points
    szs = re.findall(r'<w:sz w:val="(\d+)"', xml)
    from collections import Counter
    c = Counter(szs)
    print("  font sizes (half-points -> pt):", sorted(((int(k)/2.0, v) for k, v in c.items()), key=lambda x: -x[1])[:8])
    sszs = re.findall(r'<w:sz w:val="(\d+)"', styles)
    cs = Counter(sszs)
    print("  styles.xml sizes:", sorted(((int(k)/2.0, v) for k, v in cs.items()), key=lambda x: -x[1])[:8])
    body = xml.replace("</w:p>", "\n").replace("</w:tc>", " | ")
    text = html.unescape(re.sub(r"<[^>]+>", "", body))
    text = re.sub(r"\n{3,}", "\n\n", text).strip()
    print("  chars:", len(text), " paragraphs:", text.count("\n") + 1)
    out = os.path.join(r"D:\Projects\one2oneTutorial\.qwen\tmp",
                       os.path.splitext(os.path.basename(t))[0] + "_extracted.txt")
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(text)
    print("  ->", out)
