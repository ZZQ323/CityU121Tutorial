# -*- coding: utf-8 -*-
"""02/03 去冗余 + 05 目录重建成两列表格（可重复执行）。

- 首次运行：给 05 打基线快照 `_baseline_05_before_toc.md`（供 _check_docs.py 证明
  「目录区间以外的正文一行未删改」）。
- 再次运行：先把 05 还原到基线，再重建目录；02/03 已改过则跳过。
"""
import io
import os
import re
import shutil

BASE = os.path.dirname(os.path.abspath(__file__))
P02 = os.path.join(BASE, "02_知识框架与速查索引.md")
P03 = os.path.join(BASE, "03_MVP_MVVM_MVI_专题.md")
P05 = os.path.join(BASE, "05_考点问答全集.md")
PBASE = os.path.join(BASE, "_baseline_05_before_toc.md")


def read(p):
    raw = io.open(p, "rb").read()
    bom = raw.startswith(b"\xef\xbb\xbf")
    text = raw.decode("utf-8-sig") if bom else raw.decode("utf-8")
    return text, bom


def write(p, text, bom):
    data = text.encode("utf-8")
    if bom:
        data = b"\xef\xbb\xbf" + data
    io.open(p, "wb").write(data)


def strip_eol(l):
    return l[:-1] if l.endswith("\r") else l


def find(lines, pred, start=0):
    for k in range(start, len(lines)):
        if pred(strip_eol(lines[k])):
            return k
    raise SystemExit("marker not found: %r" % pred)


# ---------------------------------------------------------------- baseline
if not os.path.exists(PBASE):
    shutil.copyfile(P05, PBASE)
    print("baseline written:", os.path.basename(PBASE))
else:
    shutil.copyfile(PBASE, P05)
    print("05 restored from baseline:", os.path.basename(PBASE))

# ---------------------------------------------------------------- 02
text, bom = read(P02)
if "**Mock Q1 参考答案" in text:
    crlf = "\r\n" in text
    lines = text.split("\n")

    def L(s):
        return s + ("\r" if crlf else "")

    # 主题 B：删掉 Mock Q1 整段英文答案，换成指向 05 §1 的一行
    i = find(lines, lambda s: s.startswith("### 主题 B："))
    lines[i] = L("### 主题 B：四大组件与 Intent [L02 p48-69]")
    i = find(lines, lambda s: s.startswith("**Mock Q1 参考答案"))
    j = find(lines, lambda s: s.startswith("组件速记表"), i)
    lines[i:j] = [
        L("→ 完整英文答案（三种机制 + how it works + example）见 `05_考点问答全集.md` §1；组件细节见 §18–§23。"),
        L(""),
    ]

    # 主题 E：删掉 Mock Q2 整段英文答案，换成指向 05 §2 的一行
    i = find(lines, lambda s: s.startswith("### 主题 E："))
    lines[i] = L("### 主题 E：数据持久化 [ST p9-76]")
    i = find(lines, lambda s: s.startswith("**Mock Q2 参考答案"))
    j = find(lines, lambda s: s.startswith("加分句："), i)
    lines[i:j] = [
        L("→ 完整英文答案（三种机制 + how it works + example）见 `05_考点问答全集.md` §2；机制细节见 §31–§34。"),
        L(""),
    ]

    # 主题 D：指向改成 05 §3–§6 + 03 §6
    i = find(lines, lambda s: s.startswith("### 主题 D："))
    lines[i] = L("### 主题 D：架构模式 MVP/MVVM/MVI [L04] —— 答案见 05 §3–§6，答题模板见 03 §6")

    # 索引表里三处指向
    for k, l in enumerate(lines):
        s = strip_eol(l)
        if s.startswith("| communicate between apps"):
            lines[k] = L("| communicate between apps（= 05 §1） | L02 | 62-67 |")
        elif s.startswith("| persistent data / storage options"):
            lines[k] = L("| persistent data / storage options（= 05 §2） | ST | 9-11 |")
        elif s.startswith("| **Foldable / lifecycle management 设计题**"):
            lines[k] = L("| **Foldable / lifecycle management 设计题** | L8 | —（见 05 §7） |")

    # 用法块补一行分工说明
    i = find(lines, lambda s: s.startswith("> **用法**："))
    lines.insert(i + 1, L("> **分工**：本文件只做导航 + 中文要点骨架；完整英文答案、代码块与考法索引全部在 `05_考点问答全集.md`（§1 应用间通信、§2 数据持久化、§3–§6 架构、§52–§53 考法-代码索引）。"))

    # 删掉「三、预测题清单」整节
    i = find(lines, lambda s: s.startswith("## 三、预测题清单"))
    j = find(lines, lambda s: s.startswith("**最后更新**"), i)
    del lines[i:j]

    write(P02, "\n".join(lines), bom)
    print("02 rewritten, lines =", len(lines))
else:
    print("02 already applied, skipped")

# ---------------------------------------------------------------- 03
text, bom = read(P03)
if "interface UserView" in text:
    crlf = "\r\n" in text
    lines = text.split("\n")

    def L(s):
        return s + ("\r" if crlf else "")

    i = find(lines, lambda s: s.startswith("> 本文所有内容出自 L04"))
    lines.insert(i + 1, L("> **分工**：MVP/MVVM/MVI 的完整答案、代码骨架、对比表与折叠屏答案已并入 `05_考点问答全集.md` §3–§7；本文件只留 05 没有的扩展（架构动机素材、设计题答题模板、场景对号入座、答题格式提醒）。"))

    POINTERS = {
        "## 2.": "→ 见 05 §3（MVP 组件职责 + 双向数据流 + 伪代码骨架 + 优缺点）。",
        "## 3.": "→ 见 05 §4（MVVM 组件职责 + LiveData/Observer + 伪代码骨架 + 优缺点）。",
        "## 4.": "→ 见 05 §5（MVI 组件职责 + UDF + 伪代码骨架 + 优缺点）。",
        "## 5.": "→ 见 05 §6（三者对比表 + 结题金句）。",
        "## 7.": "→ 见 05 §7（折叠屏：发生什么 / 问题 / 六层解决方案 / 伪代码）。",
    }
    for prefix, pointer in POINTERS.items():
        i = find(lines, lambda s, p=prefix: s.startswith(p))
        j = find(lines, lambda s: s == "---", i)
        lines[i + 1:j] = [L(""), L(pointer), L("")]

    for k, l in enumerate(lines):
        if strip_eol(l).startswith("<贴第 2/3/4 节对应骨架"):
            lines[k] = L("<贴 05 §3–§5 的骨架（或 05 §53 F 组），改掉类名和字段>")

    write(P03, "\n".join(lines), bom)
    print("03 rewritten, lines =", len(lines))
else:
    print("03 already applied, skipped")

# ---------------------------------------------------------------- 05 TOC
text, bom = read(P05)
crlf = "\r\n" in text
lines = text.split("\n")


def L(s):
    return s + ("\r" if crlf else "")


h = find(lines, lambda s: s.startswith("## 目录"))
p1 = find(lines, lambda s: s.startswith("# Part I —"), h)
old_region = lines[h:p1]

# 1) 旧目录里的 Part 标题 + §1–§48 条目
parts = []
cur = None
for l in old_region:
    raw = strip_eol(l)
    m = re.match(r"^- \*\*(.+?)\*\*$", raw.strip())
    if m:
        cur = [m.group(1), []]
        parts.append(cur)
        continue
    m2 = re.match(r"^  - (\d+)\. (.+)$", raw)
    if m2 and cur is not None:
        cur[1].append((int(m2.group(1)), m2.group(2)))

keep_parts = [(t, e) for (t, e) in parts if e and e[0][0] <= 48]
assert len(keep_parts) == 7, [(t, len(e)) for t, e in parts]
assert sum(len(e) for _, e in keep_parts) == 48, sum(len(e) for _, e in keep_parts)

# 2) 正文里抽 Part VIII / IX 的原文条目
i49 = find(lines, lambda s: s.startswith("## 49."))
i50 = find(lines, lambda s: s.startswith("## 50."))
i51 = find(lines, lambda s: s.startswith("## 51."))
i52 = find(lines, lambda s: s.startswith("## 52."))
i53 = find(lines, lambda s: s.startswith("## 53."))

q49 = []
for l in lines[i49:i50]:
    m = re.match(r'^\*\*(Q\d+) — "(.+?)"\*\*', strip_eol(l).strip())
    if m:
        q49.append('%s — "%s"' % (m.group(1), m.group(2)))


def first_table(sec):
    rows = []
    started = False
    for l in sec:
        s = strip_eol(l)
        if s.startswith("|"):
            started = True
            cells = [c.strip() for c in s.strip().strip("|").split("|")]
            rows.append(cells)
        elif started:
            break
    return rows


q50 = []
for cells in first_table(lines[i50:i51]):
    if len(cells) >= 2 and re.match(r"^\d+$", cells[0]):
        q50.append(cells[1])

demos = []
for cells in first_table(lines[i51:i52]):
    if len(cells) >= 5 and cells[0] != "课件" and not cells[0].startswith("---") and cells[2] != "—":
        demos.append((cells[0], cells[1]))

groups = []
for l in lines[i53:]:
    m = re.match(r"^### ([A-J])\. (.+)$", strip_eol(l).strip())
    if m:
        groups.append("%s. %s" % (m.group(1), m.group(2)))

assert len(q49) == 6, q49
assert len(q50) == 23, len(q50)
assert len(demos) == 12, len(demos)
assert len(groups) == 10, len(groups)


def cell(s):
    assert "|" not in s, s
    if "<" in s:
        return "`%s`" % s
    return s


def pair_rows(entries):
    out = []
    for k in range(0, len(entries), 2):
        a = cell(entries[k])
        b = cell(entries[k + 1]) if k + 1 < len(entries) else ""
        out.append("| %s | %s |" % (a, b))
    return out


def head_row(title):
    return "| **%s** | |" % title


out = [L("## 目录 (Table of Contents)"), L("")]
out.append(L("| 考点 / 问题原文 / 代码组（左→右按顺序） | 考点 / 问题原文 / 代码组（左→右按顺序） |"))
out.append(L("|---|---|"))

for title, entries in keep_parts:
    out.append(L(head_row(title)))
    out.extend(L(r) for r in pair_rows(["%d. %s" % (n, t) for (n, t) in entries]))

out.append(L(head_row("Part VIII 老师 PPT 提问与课堂演示")))
out.append(L(head_row("§49 老师 PPT 上的 Question 幻灯片（6 问）")))
out.extend(L(r) for r in pair_rows(["§49 " + q for q in q49]))
out.append(L(head_row("§50 提问式标题（技术类 23 条）")))
out.extend(L(r) for r in pair_rows(["§50-%d %s" % (k + 1, t) for k, t in enumerate(q50)]))
out.append(L(head_row("§51 课堂演示 / Lab demos（12 条）")))
out.extend(L(r) for r in pair_rows(["§51 %s — %s" % (deck, what) for deck, what in demos]))

out.append(L(head_row("Part IX 考法-代码合体索引")))
out.append(L(head_row("§52 索引表（先查这张表）")))
out.append(L("| §52 索引表：05 考点 ↔ 代码块 ↔ 考法（先查这张表）🔴 | |"))
out.append(L(head_row("§53 代码块（按考法分组 A–J）")))
out.extend(L(r) for r in pair_rows(["§53 " + g for g in groups]))

out.append(L(""))
out.append(L("---"))
out.append(L(""))

lines[h:p1] = out
write(P05, "\n".join(lines), bom)
print("05 TOC rebuilt: %d lines in new region (old %d)" % (len(out), len(old_region)))
print("entries: parts_I_VII=%d q49=%d q50=%d demos=%d groups=%d total=%d"
      % (sum(len(e) for _, e in keep_parts), len(q49), len(q50), len(demos), len(groups),
         sum(len(e) for _, e in keep_parts) + len(q49) + len(q50) + len(demos) + len(groups) + 1))
