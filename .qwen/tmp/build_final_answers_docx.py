import re
from pathlib import Path

from docx import Document
from docx.enum.text import WD_BREAK
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

TASKS = Path(r"D:\Projects\one2oneTutorial\cityU\CS5285\final\tasks")
CODES = ["1314A", "2020A", "1112A", "1011A", "0910A", "0809A", "0708A", "0304B", "0102B"]
OUT = TASKS / "CS5285_期末真题答案全集.docx"
C_TITLE = RGBColor(0x1F, 0x3A, 0x5F)
C_Q = RGBColor(0x00, 0x00, 0x00)
C_STEM = RGBColor(0x1F, 0x4E, 0x79)
C_ANA = RGBColor(0x37, 0x56, 0x23)
C_ANS = RGBColor(0x84, 0x3C, 0x0C)
C_QUOTE = RGBColor(0x59, 0x59, 0x59)


def set_font(run, size=None, bold=None, color=None, mono=False, italic=None):
    run.font.name = "Consolas" if mono else "Times New Roman"
    rpr = run._element.get_or_add_rPr()
    rfonts = rpr.find(qn("w:rFonts"))
    if rfonts is None:
        rfonts = OxmlElement("w:rFonts")
        rpr.append(rfonts)
    rfonts.set(qn("w:eastAsia"), "宋体")
    if size is not None:
        run.font.size = Pt(size)
    if bold is not None:
        run.font.bold = bold
    if italic is not None:
        run.font.italic = italic
    if color is not None:
        run.font.color.rgb = color


def add_rich(par, text, size=10.5, bold=False, color=None, italic=None):
    for tok in re.split(r"(\*\*.+?\*\*|`[^`]+`)", text):
        if not tok:
            continue
        if tok.startswith("**") and tok.endswith("**") and len(tok) > 4:
            set_font(par.add_run(tok[2:-2]), size, True, color, italic=italic)
        elif tok.startswith("`") and tok.endswith("`") and len(tok) > 2:
            set_font(par.add_run(tok[1:-1]), size - 0.5, bold, color, mono=True, italic=italic)
        else:
            set_font(par.add_run(tok), size, bold, color, italic=italic)


def shade(par, fill="F2F2F2"):
    ppr = par._p.get_or_add_pPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), fill)
    ppr.append(shd)


def bottom_border(par):
    ppr = par._p.get_or_add_pPr()
    pbdr = OxmlElement("w:pBdr")
    bottom = OxmlElement("w:bottom")
    bottom.set(qn("w:val"), "single")
    bottom.set(qn("w:sz"), "6")
    bottom.set(qn("w:space"), "1")
    bottom.set(qn("w:color"), "1F3A5F")
    pbdr.append(bottom)
    ppr.append(pbdr)


doc = Document()
sec = doc.sections[0]
sec.page_width, sec.page_height = Cm(21.0), Cm(29.7)
sec.left_margin = sec.right_margin = Cm(1.9)
sec.top_margin = sec.bottom_margin = Cm(1.8)
normal = doc.styles["Normal"]
normal.font.name = "Times New Roman"
normal.font.size = Pt(10.5)
normal.element.rPr.rFonts.set(qn("w:eastAsia"), "宋体")
normal.paragraph_format.space_after = Pt(3)
normal.paragraph_format.line_spacing = 1.12

ID_RE = re.compile(r"Q\d+(?:\([a-z]\)|\([ivx]+\))*")
papers = []
for code in CODES:
    text = (TASKS / f"CS5285-{code}_答案.md").read_text(encoding="utf-8")
    title = text.splitlines()[0].lstrip("# ").strip()
    m = re.search(r"题目清单：(.+)", text)
    papers.append((code, title, len(ID_RE.findall(m.group(1))), text))

# ---- cover / TOC ----
p = doc.add_paragraph()
p.alignment = 1
set_font(p.add_run("CS5285 期末真题答案全集"), 20, True, C_TITLE)
p = doc.add_paragraph()
p.alignment = 1
set_font(p.add_run("9 份历年真题 · 共 208 题 · 题目 → 分析（中文）→ 回答（简练英文）"), 11, False, C_QUOTE)
p = doc.add_paragraph()
set_font(p.add_run("目录（按近年卷优先排序；每卷新起一页）"), 12, True, C_TITLE)
bottom_border(p)
for code, title, n, _ in papers:
    p = doc.add_paragraph()
    set_font(p.add_run(f"{code}  "), 11, True, C_Q)
    set_font(p.add_run(title), 11, False, None)
    set_font(p.add_run(f"   —— {n} 题"), 10.5, False, C_QUOTE)
p = doc.add_paragraph()
set_font(p.add_run("说明：题目为英文原题转写；「分析」为中文思路与易错点；「回答」为可直接上卷的简练英文答案。无官方答案存档的题目为推导，口径对齐 QuestionTypes/ 六份框架与考场速查表 v3.3。"), 9.5, False, C_QUOTE, italic=True)


def flush_code(buf):
    if not buf:
        return
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.left_indent = Cm(0.3)
    for idx, ln in enumerate(buf):
        if idx:
            p.add_run().add_break()
        set_font(p.add_run(ln.rstrip("\n")), 9, mono=False)
        for r in p.runs[-1:]:
            r.font.name = "Consolas"
    shade(p)


for pi, (code, title, n, text) in enumerate(papers):
    lines = text.splitlines()
    in_code, buf = False, []
    for line in lines:
        if line.strip().startswith("```"):
            if in_code:
                flush_code(buf)
                buf, in_code = [], False
            else:
                in_code = True
            continue
        if in_code:
            buf.append(line)
            continue
        s = line.rstrip()
        if not s or s == "---":
            continue
        if s.startswith("# "):
            p = doc.add_paragraph()
            if pi:
                p.paragraph_format.page_break_before = True
            p.paragraph_format.space_before = Pt(0)
            p.paragraph_format.space_after = Pt(6)
            set_font(p.add_run(s[2:].strip()), 16, True, C_TITLE)
            bottom_border(p)
        elif s.startswith("## "):
            p = doc.add_paragraph()
            p.paragraph_format.space_before = Pt(12)
            p.paragraph_format.space_after = Pt(4)
            p.paragraph_format.keep_with_next = True
            set_font(p.add_run(s[3:].strip()), 12.5, True, C_Q)
        elif s.startswith("### "):
            label = s[4:].strip()
            color = {"题目": C_STEM, "分析": C_ANA, "回答": C_ANS}.get(label, C_Q)
            p = doc.add_paragraph()
            p.paragraph_format.space_before = Pt(4)
            p.paragraph_format.space_after = Pt(2)
            p.paragraph_format.keep_with_next = True
            set_font(p.add_run(f"■ {label}"), 10.5, True, color)
        elif s.startswith("> "):
            p = doc.add_paragraph()
            p.paragraph_format.left_indent = Cm(0.4)
            p.paragraph_format.space_after = Pt(2)
            add_rich(p, s[2:].strip(), 9.5, False, C_QUOTE, italic=True)
        elif s.startswith("**Q1 题干") or s.startswith("**Q"):
            p = doc.add_paragraph()
            add_rich(p, s, 10.5)
        else:
            p = doc.add_paragraph()
            if s.startswith("- ") or re.match(r"^\d+\. ", s):
                p.paragraph_format.left_indent = Cm(0.5)
                p.paragraph_format.first_line_indent = Cm(-0.5)
            add_rich(p, s, 10.5)

doc.core_properties.title = "CS5285 期末真题答案全集"
doc.save(OUT)
print(f"DOCX_OK {OUT} papers={len(papers)} questions={sum(x[2] for x in papers)} bytes={OUT.stat().st_size}")
