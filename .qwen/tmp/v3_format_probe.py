# -*- coding: utf-8 -*-
"""Read-only probe of the v3 DOCX: page setup + fonts + sizes (no modification)."""
import re, sys, zipfile
from collections import Counter

DOCX = r"D:\Projects\one2oneTutorial\cityU\CS5285\cheatSheet\CS5285_期末考场速查_v3.docx"
z = zipfile.ZipFile(DOCX)
doc = z.read("word/document.xml").decode("utf-8")
sty = z.read("word/styles.xml").decode("utf-8")


def attrs(s):
    return dict(re.findall(r'w:(\w+)="([^"]*)"', s))


pgsz = attrs(re.search(r"<w:pgSz([^>]*)/>", doc).group(1))
pgmar = attrs(re.search(r"<w:pgMar([^>]*)/>", doc).group(1))
cols = attrs(re.search(r"<w:cols([^>]*)/>", doc).group(1))
ascii_fonts = set(re.findall(r'<w:rFonts[^>]*w:ascii="([^"]+)"', doc)) | set(re.findall(r'<w:rFonts[^>]*w:ascii="([^"]+)"', sty))
sz = Counter(re.findall(r'<w:sz w:val="(\d+)"/>', doc))
line = Counter((a, b) for a, b in re.findall(r'<w:spacing[^>]*w:line="(\d+)"[^>]*w:lineRule="(\w+)"', doc))
rsp = set(re.findall(r'<w:spacing w:val="(-?\d+)"/>', doc))
dsz = re.search(r"<w:docDefaults>.*?<w:sz w:val=\"(\d+)\"", sty, re.S).group(1)
dline = re.search(r"<w:docDefaults>.*?w:line=\"(\d+)\" w:lineRule=\"(\w+)\"", sty, re.S).groups()

ok = (pgsz.get("w") == "16838" and pgsz.get("h") == "11906" and pgsz.get("orient") == "landscape"
      and all(pgmar.get(k) == "57" for k in ("top", "right", "bottom", "left"))
      and cols.get("num") == "5" and cols.get("space") == "0"
      and ascii_fonts == {"Times New Roman"}
      and dsz == "14" and sz.most_common(1)[0][0] == "14"
      and dline == ("160", "exact") and line.most_common(1)[0][0] == ("160", "exact")
      and rsp == {"-10"})
print("pgSz %sx%s %s | pgMar %s | cols %s space %s | %s | sz %s (default %s, body %s) | line %s exact (default %s) | spacing %s | FORMAT_OK=%d"
      % (pgsz.get("w"), pgsz.get("h"), pgsz.get("orient"),
         "/".join(pgmar.get(k, "?") for k in ("top", "right", "bottom", "left")),
         cols.get("num"), cols.get("space"), ",".join(sorted(ascii_fonts)),
         "14", dsz, sz.most_common(1)[0][0], line.most_common(1)[0][0][0], dline[0],
         ",".join(sorted(rsp)), 1 if ok else 0))
print("SZ_HISTOGRAM", dict(sz), "| LINE_HISTOGRAM", {("%s/%s" % k): v for k, v in line.items()})
