# -*- coding: utf-8 -*-
"""Verify the 8 gap items landed in v3.docx and the ElGamal typo is gone."""
import os
import re
import sys
import zipfile

sys.stdout.reconfigure(encoding="utf-8")
DOCX = r"D:\Projects\one2oneTutorial\cityU\CS5285\cheatSheet\CS5285_期末考场速查_v3.docx"
with zipfile.ZipFile(DOCX) as z:
    xml = z.read("word/document.xml").decode("utf-8")
paras = re.findall(r"<w:p>.*?</w:p>", xml, flags=re.S)
texts = ["".join(re.findall(r"<w:t[^>]*>(.*?)</w:t>", p, flags=re.S)) for p in paras]
texts = [t.replace("&lt;", "<").replace("&gt;", ">").replace("&amp;", "&") for t in texts]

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
MUST_NOT = ["A^(x−1)", "A^(x-1)"]

ok = True
for label, needle in MUST:
    hit = [i for i, t in enumerate(texts) if needle in t]
    print("%-14s %s  paras=%s" % (label, "OK " if hit else "MISSING", hit[:3]))
    ok &= bool(hit)
for needle in MUST_NOT:
    hit = [i for i, t in enumerate(texts) if needle in t]
    print("%-14s %s  paras=%s" % ("typo gone", "OK " if not hit else "STILL_PRESENT", hit))
    ok &= not hit
print("PARAS=%d BYTES=%d" % (len(texts), os.path.getsize(DOCX)))
print("VERIFY_OK=%d" % (1 if ok else 0))
sys.exit(0 if ok else 1)
