# -*- coding: utf-8 -*-
"""Build slide_images/manifest.md from the extracted PNGs + `pdfimages -list` metadata.

Run:  python "D:\\Projects\\one2oneTutorial\\cityU\\EE5415\\期末考试\\slide_images\\build_manifest.py"
"""
import io
import os
import re
import subprocess
import sys

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")

ROOT = r"D:\Projects\one2oneTutorial\cityU\EE5415"
IMG = os.path.join(ROOT, "期末考试", "slide_images")
PDF_DIRS = [os.path.join(ROOT, "canvas_files"), os.path.join(ROOT, "机考")]


def find_pdf(deck):
    for d in PDF_DIRS:
        p = os.path.join(d, deck + ".pdf")
        if os.path.exists(p):
            return p
    return None


def parse_list(pdf):
    """Return {(page, num): {type, w, h, enc, size}} from `pdfimages -list`."""
    out = subprocess.run(
        ["pdfimages", "-list", pdf],
        capture_output=True, text=True, encoding="utf-8", errors="replace",
    ).stdout
    rows = {}
    for line in out.splitlines():
        parts = line.split()
        if len(parts) < 15 or not parts[0].isdigit():
            continue
        rows[(int(parts[0]), int(parts[1]))] = dict(
            type=parts[2], w=int(parts[3]), h=int(parts[4]), enc=parts[8], size=parts[11]
        )
    return rows


PAT = re.compile(r"^(?P<deck>.+)-(?P<page>\d{3})-(?P<num>\d{3})\.png$")

entries, missing_meta, list_not_extracted = [], [], []

for deck in sorted(os.listdir(IMG)):
    ddir = os.path.join(IMG, deck)
    if not os.path.isdir(ddir):
        continue
    pdf = find_pdf(deck)
    meta = parse_list(pdf) if pdf else {}
    seen = set()
    for f in sorted(x for x in os.listdir(ddir) if x.endswith(".png")):
        m = PAT.match(f)
        if not m:
            continue
        key = (int(m.group("page")), int(m.group("num")))
        seen.add(key)
        info = meta.get(key)
        if info is None:
            missing_meta.append(deck + "/" + f)
            info = dict(type="?", w=0, h=0, enc="?", size="?")
        kb = round(os.path.getsize(os.path.join(ddir, f)) / 1024, 1)
        cand = info["type"] == "image" and info["w"] >= 500 and info["h"] >= 150
        entries.append(
            dict(deck=deck, page=key[0], num=key[1], file=deck + "/" + f,
                 type=info["type"], w=info["w"], h=info["h"], enc=info["enc"],
                 kb=kb, cand="YES" if cand else "no")
        )
    for k, v in meta.items():
        if k not in seen:
            list_not_extracted.append((deck, k[0], k[1], v["type"]))

png_total = sum(
    1 for _, _, files in os.walk(IMG) for f in files if f.lower().endswith(".png")
)

lines = []
lines.append("# slide_images — 课件图片清单 (manifest)\n")
lines.append("> 由 `build_manifest.py` 生成；数据来源 = 实际抽出的 PNG 文件 + `pdfimages -list` 元数据。\n")
lines.append("- 抽取命令：`pdfimages -png -p <pdf> slide_images/<deck>/<deck>`（`-p` = 文件名带页码，全部转 PNG）")
lines.append("- 文件名规则：`<deck>-<页码3位>-<图片序号3位>.png`（页码 = PDF 页码，即打印页码）")
lines.append("- `type`：`image` = 图片本体；`smask` = alpha 蒙版（单独抽出，通常无内容价值）")
lines.append("- `cand`（候选代码图）= `type==image` 且 `宽>=500 且 高>=150`；**仅为筛选启发式，是否含代码需人工看图确认**")
lines.append("- 未做任何图片识别/转写（等检视后另开 goal）\n")
lines.append("| # | deck | page | file | type | WxH | enc | KB | cand |")
lines.append("|---|---|---|---|---|---|---|---|---|")
for i, e in enumerate(entries, 1):
    lines.append(
        "| %d | %s | %d | %s | %s | %dx%d | %s | %s | %s |"
        % (i, e["deck"], e["page"], e["file"], e["type"], e["w"], e["h"], e["enc"], e["kb"], e["cand"])
    )

with open(os.path.join(IMG, "manifest.md"), "w", encoding="utf-8") as fh:
    fh.write("\n".join(lines) + "\n")

print("manifest rows      :", len(entries))
print("png files on disk  :", png_total)
print("candidates (YES)   :", sum(1 for e in entries if e["cand"] == "YES"))
print("files w/o metadata :", len(missing_meta))
print("list entries w/o file:", len(list_not_extracted))
print("decks              :", len({e["deck"] for e in entries}))
for d in sorted({e["deck"] for e in entries}):
    print("  %-38s %4d files" % (d, sum(1 for e in entries if e["deck"] == d)))
