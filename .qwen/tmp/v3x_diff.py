# -*- coding: utf-8 -*-
"""Paragraph-level diff: what did the edited copy drop or shorten relative to v3?"""
import difflib
import os
import re
import sys
import zipfile

sys.stdout.reconfigure(encoding="utf-8")
BASE = r"D:\Projects\one2oneTutorial\cityU\CS5285\cheatSheet"
A = os.path.join(BASE, "CS5285_期末考场速查_v3.docx")
B = os.path.join(BASE, sys.argv[1])
OUT = sys.argv[2]

MUST = [
    ("1 ElGamal fix", "s = A^x mod p"),
    ("2 CFB/OFB", "CFB: C_i = P_i"),
    ("2 CFB/OFB", "OFB: S_i = E(K, S_{i-1})"),
    ("3 DESX", "DES_K(P ⊕ W1)"),
    ("4 ext-Euclid", "扩展欧几里得"),
    ("5 freshness", "窗口内重放"),
    ("6 two-party", "两方无 TTP"),
    ("7 0809 MAC", "0809 卷变体"),
    ("8 OTP", "TOTP"),
    ("9 lost block", "1 block error, then recovers"),
    ("10 sign size", "cannot sign a message larger than n"),
    ("11 n(n-1)/2", "n(n−1)/2"),
    ("12 CTR not MAC", "keystream ⊕ P_n"),
    ("13 3DES eff", "2-key ≈ 80"),
    ("14 TLS1.3", "5 个 cipher suite"),
    ("14 TLS1.3", "100–200"),
]


def paras(path):
    with zipfile.ZipFile(path) as z:
        xml = z.read("word/document.xml").decode("utf-8")
    ps = re.findall(r"<w:p(?:\s[^>]*)?>.*?</w:p>", xml, flags=re.S)
    out = []
    for p in ps:
        t = "".join(re.findall(r"<w:t(?:\s[^>]*)?>(.*?)</w:t>", p, flags=re.S))
        t = (t.replace("&lt;", "<").replace("&gt;", ">").replace("&amp;", "&")
              .replace("&quot;", '"').replace("&apos;", "'"))
        t = re.sub(r"\s+", " ", t).strip()
        if t:
            out.append(t)
    return out


a, b = paras(A), paras(B)
L = []
L.append("v3   : %d paras, %d chars, %d bytes" % (len(a), sum(map(len, a)), os.path.getsize(A)))
L.append("new  : %d paras, %d chars, %d bytes" % (len(b), sum(map(len, b)), os.path.getsize(B)))
sizes = {}
with zipfile.ZipFile(B) as z:
    xml = z.read("word/document.xml").decode("utf-8")
for v in re.findall(r'<w:sz w:val="(\d+)"/>', xml):
    sizes[v] = sizes.get(v, 0) + 1
L.append("new font sizes (half-pt): %s" % sizes)

sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
events = []
for tag, i1, i2, j1, j2 in sm.get_opcodes():
    if tag == "delete":
        for k in range(i1, i2):
            events.append((k, "DEL", a[k]))
    elif tag == "insert":
        for k in range(j1, j2):
            events.append((i1, "ADD", b[k]))
    elif tag == "replace":
        old, new = a[i1:i2], b[j1:j2]
        used = set()
        for oi, x in enumerate(old):
            best, bi, br = None, -1, 0.0
            for k, y in enumerate(new):
                if k in used:
                    continue
                r = difflib.SequenceMatcher(None, x, y, autojunk=False).ratio()
                if r > br:
                    best, bi, br = y, k, r
            if br >= 0.6:
                used.add(bi)
                cm = difflib.SequenceMatcher(None, x, best, autojunk=False)
                rem = [x[t1:t2] for tg, t1, t2, u1, u2 in cm.get_opcodes() if tg in ("delete", "replace") and x[t1:t2].strip()]
                ins = [best[u1:u2] for tg, t1, t2, u1, u2 in cm.get_opcodes() if tg in ("insert", "replace") and best[u1:u2].strip()]
                events.append((i1 + oi, "MOD", (x, best, rem, ins)))
            else:
                events.append((i1 + oi, "DEL", x))
        for k, y in enumerate(new):
            if k not in used:
                events.append((i1, "ADD", y))
events.sort(key=lambda e: e[0])

n_del = sum(1 for e in events if e[1] == "DEL")
n_mod = sum(1 for e in events if e[1] == "MOD")
n_add = sum(1 for e in events if e[1] == "ADD")
L.append("deleted=%d modified=%d added=%d" % (n_del, n_mod, n_add))
L.append("")

for i, kind, payload in events:
    if kind == "DEL":
        L.append("[DEL v3#%d] %s" % (i, payload))
    elif kind == "MOD":
        x, y, rem, ins = payload
        L.append("[MOD v3#%d] %s" % (i, y if len(y) <= 160 else y[:160] + "…"))
        for r in rem:
            L.append("      - %s" % r)
        for r in ins:
            L.append("      + %s" % r)
    else:
        L.append("[ADD] %s" % (payload if len(payload) <= 160 else payload[:160] + "…"))

L.append("")
L.append("== MUST needles in new ==")
allb = "\n".join(b)
for label, needle in MUST:
    L.append("%-14s %s" % (label, "OK" if needle in allb else "MISSING"))

with open(OUT, "w", encoding="utf-8") as f:
    f.write("\n".join(L))
print("\n".join(L[:4]))
print("report ->", OUT)
