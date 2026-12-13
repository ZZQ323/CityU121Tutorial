# -*- coding: utf-8 -*-
"""Batch-reformat the five remaining CS5285 framework files into the layout
approved for 计算机安全答题框架.md.

Layout per entry (identical to the approved file):

    ### 条目 N · 标题

    **一、考过**：
    - bullet
      - sub-bullet

    ---
    <blank>
    <blank>
    **二、 可抄英文答案**：
    - bullet
    (fenced code blocks / markdown tables kept verbatim)

    ---
    <blank>
    <blank>
    **三、为什么**：
    plain line
    plain line

    <blank>
    <blank>
    **四、背 or 懂**：inline

    <blank>
    **五、cheatsheet**：
    - `...`

    <blank>

Only whitespace, bullet markers, backticks and the five section labels change.
The colon that follows each label keeps the character the source used.
"""
import io, os, re

ROOT = "D:\\Projects\\one2oneTutorial"
QD = os.path.join(ROOT, "cityU", "CS5285", "QuestionTypes")

FILES = ["认证协议答题框架.md", "块模式答题框架.md", "网络协议安全答题框架.md",
         "密钥管理答题框架.md", "无线与计算扫尾答题框架.md"]

# new label text, without the surrounding ** and without any qualifier
NEW_NAME = {
    "①": "一、考过",
    "②": "二、 可抄英文答案",
    "③": "三、为什么",
    "④": "四、背 or 懂",
    "⑤": "五、cheatsheet",
}

MARK_RE = re.compile(r'^\*\*([①②③④⑤])\s*([^*]*?)\s*(（[^）]*）)?\*\*([：:])?(.*)$')

OPEN = {"(": ")", "[": "]", "{": "}", "（": "）", "【": "】"}
CLOSE = {")": "(", "]": "[", "}": "{", "）": "（", "】": "【"}

# a new clause may start with these after a sentence end
CUT_AFTER = set('ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"“*【（(')
ROMAN = re.compile(r'^(i{1,3}v?|iv|vi{0,3}|ix|x)\.[ ]')
ENUM = re.compile(r'^\([0-9]+\)|^\([ivx]+\)|^\([a-z]\)')
SENT_END = ".?!"
# an abbreviation dot is not a sentence end
ABBREV = re.compile(r'(?:^|[^A-Za-z])(?:i\.e|e\.g|etc|vs|cf|al|resp|Mr|Ms|Dr|Prof|St|No|Fig|Sec|Ex|approx|inc|ltd|jr|sr)\.$',
                     re.IGNORECASE)
BULLET_RE = re.compile(r'^\s*(-\s|\d+\.\s)')
LONG = 200
SUBCLAUSE_MIN = 20


# --------------------------------------------------------------------------- #
# scanner
# --------------------------------------------------------------------------- #
def states(text):
    """Per-character (in_quote_before, in_tick_before, depth_before)."""
    out = []
    depth = 0
    in_quote = False
    in_tick = False
    for ch in text:
        out.append((in_quote, in_tick, depth))
        if in_tick:
            if ch == "`":
                in_tick = False
            continue
        if in_quote:
            if ch == '"':
                in_quote = False
            continue
        if ch == "`":
            in_tick = True
        elif ch == '"':
            in_quote = True
        elif ch in OPEN:
            depth += 1
        elif ch in CLOSE:
            depth = max(0, depth - 1)
    return out


def cut_positions(text, semi="none", cn_period=False, enum=False):
    """Boundary indices where a new part may start (the delimiter stays left)."""
    st = states(text)
    n = len(text)
    cuts = []
    i = 0
    while i < n:
        q, t, d = st[i]
        ch = text[i]
        if not q and not t and d == 0:
            # enumerator "(1)" / "(i)" / "(a)" starts a new item when it follows
            # a sentence end or begins the text
            if enum and ch == "(" and ENUM.match(text[i:]):
                k = i - 1
                while k >= 0 and text[k] == " ":
                    k -= 1
                if k < 0 or text[k] in SENT_END:
                    cuts.append(i)
                    i += 1
                    continue
            if cn_period and ch == "。":
                cuts.append(i + 1)
                i += 1
                continue
            if ch in ".?!":
                # 'i.e.' / 'etc.' / 'No.' etc. are not sentence ends
                if ABBREV.search(text[max(0, i - 12):i + 1]):
                    i += 1
                    continue
                # a standalone list number ('1. ') is not a sentence end
                if i > 0 and text[i - 1].isdigit() and (i < 2 or text[i - 2] == " "):
                    i += 1
                    continue
                j = i + 1
                while j < n and text[j] == " ":
                    j += 1
                if j > i + 1 and j < n:
                    nxt = text[j]
                    if nxt in CUT_AFTER or ROMAN.match(text[j:]):
                        cuts.append(j)
                        i = j
                        continue
            if ch == ";" and semi != "none":
                j = i + 1
                while j < n and text[j] == " ":
                    j += 1
                if j > i + 1 and j < n:
                    if semi == "any":
                        cuts.append(j)
                        i = j
                        continue
                    if semi == "bold":
                        if text.startswith("**", j):
                            cuts.append(j)
                            i = j
                            continue
                    elif text[j] in CUT_AFTER or ROMAN.match(text[j:]):
                        cuts.append(j)
                        i = j
                        continue
        i += 1
    return cuts


def split_at(text, cuts):
    """Split text at the given boundary indices; empty parts are dropped."""
    parts = []
    prev = 0
    for c in cuts:
        if c <= prev:
            continue
        parts.append(text[prev:c])
        prev = c
    parts.append(text[prev:])
    return [p for p in parts if p.strip()]


def quote_regions(text):
    """[(start, end, inner)] for ASCII double-quoted regions."""
    st = states(text)
    regions = []
    i = 0
    n = len(text)
    while i < n:
        if text[i] == '"' and not st[i][0] and not st[i][1]:
            j = i + 1
            while j < n and text[j] != '"':
                j += 1
            if j < n:
                regions.append((i, j, text[i + 1:j]))
                i = j + 1
                continue
        i += 1
    return regions


# --------------------------------------------------------------------------- #
# section 1  (考过)
# --------------------------------------------------------------------------- #
def render_sec1(body):
    """考过 body -> list of (level, text).

    A '；' outside a quoted stem starts a new bullet; inside a quoted stem the
    sentences become sub-bullets (this is the approved file's convention).
    """
    st = states(body)
    breaks = [i + 1 for i, ch in enumerate(body)
              if ch == "；" and not st[i][0] and not st[i][1] and st[i][2] == 0]
    frags = split_at(body, sorted(breaks))

    out = []
    for frag in frags:
        regions = quote_regions(frag)
        if not regions:
            out.append((0, frag.strip()))
            continue
        pos = 0
        group = []
        for (a, b, inner) in regions:
            pre = frag[pos:a]
            sents = split_at(inner, cut_positions(inner, semi="bold", enum=True))
            # a quoted exam stem joined with '…' reads better split there
            joined = []
            for s in sents:
                bounds = [m.end() for m in re.finditer("…", s)]
                joined.extend([x.strip() for x in split_at(s, bounds) if x.strip()])
            sents = joined
            if len(sents) <= 1:
                group.append((0, pre + '"' + inner.strip() + '"'))
            else:
                group.append((0, pre + '"' + sents[0].strip()))
                for s in sents[1:-1]:
                    group.append((1, s.strip()))
                group.append((1, sents[-1].strip() + '"'))
            pos = b + 1
        trail = frag[pos:]
        if group:
            lvl, txt = group[-1]
            group[-1] = (lvl, txt + trail)
        out.extend(group)
    return out


# --------------------------------------------------------------------------- #
# section 2  (可抄英文答案)
# --------------------------------------------------------------------------- #
def split_subclauses(sent):
    """';' + uppercase -> (first clause, [rest]) when the rest is substantial."""
    st = states(sent)
    cuts = []
    i = 0
    n = len(sent)
    while i < n:
        q, t, d = st[i]
        if not q and not t and d == 0 and sent[i] == ";":
            j = i + 1
            while j < n and sent[j] == " ":
                j += 1
            if j > i + 1 and j < n and sent[j] in CUT_AFTER:
                cuts.append(j)
                i = j
                continue
        i += 1
    if not cuts:
        return None
    parts = split_at(sent, cuts)
    parts = [p.strip() for p in parts]
    parts = [p for p in parts if p]
    if len(parts) < 2:
        return None
    if len(parts[-1]) < SUBCLAUSE_MIN:
        return None
    return parts


ENUM_SPLIT = re.compile(r'(?=\(\d+\))')


def prose_to_bullets(line):
    """One prose line of ② -> list of (level, text)."""
    out = []
    for sent in split_at(line, cut_positions(line, semi="none", enum=True)):
        sent = sent.strip()
        if not sent:
            continue
        # 'lead-in: (1) ... ; (2) ...'  -> lead-in bullet + numbered sub-bullets
        m = re.match(r'^(.*?:)\s*(\(\d+\).*)$', sent)
        if m and ";" in m.group(2):
            out.append((0, m.group(1).strip()))
            for part in ENUM_SPLIT.split(m.group(2)):
                part = part.strip()
                if part:
                    out.append((1, part))
            continue
        parts = split_subclauses(sent)
        if parts:
            out.append((0, parts[0]))
            for part in parts[1:]:
                out.append((1, part))
            continue
        out.append((0, sent))
    return out


BULLET_STRIP = re.compile(r'^\s*(?:-\s+|\d+\.\s+)')
NUMBERED = re.compile(r'^\s*(\d+\.\s+)')


def render_sec2(body_lines):
    """② body (source lines) -> ordered list of items.

    An item is ('raw', [lines]) for a fenced block / table,
    ('bul', (level, text)) for a '- ' bullet, or
    ('num', (level, text)) for a numbered item (numbering kept as written).
    """
    items = []
    lead_level = None          # level of the bullet that ends with ':'
    i = 0
    n = len(body_lines)
    while i < n:
        line = body_lines[i]
        s = line.strip()
        if not s:
            i += 1
            continue
        if s == "```":
            fence = [line]
            i += 1
            while i < n:
                fence.append(body_lines[i])
                if body_lines[i].strip() == "```":
                    i += 1
                    break
                i += 1
            items.append(("raw", fence))
            lead_level = None
            continue
        if s.startswith("|"):
            table = []
            while i < n and body_lines[i].strip().startswith("|"):
                table.append(body_lines[i])
                i += 1
            items.append(("raw", table))
            lead_level = None
            continue
        m = NUMBERED.match(line)
        if m:
            text = line.strip()
            lvl = 0 if lead_level is None else min(lead_level + 1, 3)
            # a numbered run ("1. ... 2. ... 3. ...") becomes one numbered item per number
            marks = [mm.start(1) for mm in re.finditer(r"(?:^|\s)(\d+\.\s)", text)]
            if len(marks) > 1:
                for k in range(len(marks)):
                    a = marks[k]
                    b = marks[k + 1] if k + 1 < len(marks) else len(text)
                    chunk = text[a:b].strip()
                    if chunk:
                        items.append(("num", (lvl, chunk)))
            else:
                items.append(("num", (lvl, m.group(1) + BULLET_STRIP.sub("", text).strip())))
            i += 1
            continue
        if BULLET_RE.match(line):
            text = BULLET_STRIP.sub("", line).strip()
            lvl = 0 if lead_level is None else min(lead_level + 1, 3)
            items.append(("bul", (lvl, text)))
            i += 1
            continue
        base = 0 if lead_level is None else min(lead_level + 1, 3)
        for lvl, txt in prose_to_bullets(line):
            items.append(("bul", (lvl if lvl else base, txt)))
            lead_level = lvl if txt.endswith(":") else None
        i += 1
    return items


def flatten_sec2(items):
    """Items -> output lines, with long bullets broken up."""
    out = []
    pending = []

    def flush():
        if not pending:
            return
        for kind, lvl, txt in pending:
            if kind == "bul":
                for l2, t2 in split_long([(lvl, txt)]):
                    out.append(("  " * l2) + "- " + t2)
            else:
                out.append(("  " * lvl) + txt)
        pending.clear()

    for kind, payload in items:
        if kind == "raw":
            flush()
            if out and out[-1] != "":
                out.append("")
            out.extend(payload)
            out.append("")
            continue
        pending.append((kind, payload[0], payload[1]))
    flush()
    while out and out[-1] == "":
        out.pop()
    return out


# --------------------------------------------------------------------------- #
# section 3 (为什么)  /  4 (背 or 懂)  /  5 (cheatsheet)
# --------------------------------------------------------------------------- #
def render_sec3(body_lines):
    """为什么 section: plain lines, split at '。' like the approved file.

    If the whole body would stay a single line, split further at a top-level
    '；' (keeping it on the left part) or at '——' so it stays scannable.
    """
    parts = []
    for line in body_lines:
        st = states(line)
        cuts = [i + 1 for i, ch in enumerate(line)
                if ch == "。" and not st[i][0] and not st[i][1] and st[i][2] == 0]
        for p in split_at(line, cuts):
            p = p.strip()
            if p:
                parts.append(p)
    if len(parts) >= 2:
        return parts
    # single sentence: open it up at '；' / '——'
    out = []
    for p in parts:
        st = states(p)
        sc = [i + 1 for i, ch in enumerate(p)
              if ch == "；" and not st[i][0] and not st[i][1] and st[i][2] == 0]
        if sc:
            mid = sc[len(sc) // 2] - 1
            out.append(p[:mid + 1].strip())
            out.append(p[mid + 1:].strip())
            continue
        if "——" in p:
            mid = p.index("——")
            out.append(p[:mid + 2].strip())
            out.append(p[mid + 2:].strip())
            continue
        out.append(p)
    return [x for x in out if x]


def render_sec5(body):
    body = body.strip()
    if body.startswith("`") and body.endswith("`") and len(body) > 1:
        inner = body[1:-1]
    else:
        inner = body
    out = []
    for p in split_at(inner, cut_positions(inner, semi="any")):
        p = p.strip()
        if p:
            out.append("- `" + p + "`")
    return out


# --------------------------------------------------------------------------- #
# long-bullet pass (mirror split_long_bullets.py / split_semicolons.py)
# --------------------------------------------------------------------------- #
def split_long(bullets):
    """bullets: [(level, text)] -> [(level, text)] with long ones broken up."""
    out = []
    for lvl, txt in bullets:
        if len(txt) <= LONG or "`" in txt:
            out.append((lvl, txt))
            continue
        parts = [p.strip() for p in split_at(txt, cut_positions(txt, enum=True))
                 if p.strip()]
        if len(parts) <= 1:
            parts = [p.strip() for p in split_at(txt, cut_positions(txt, semi="upper"))
                     if p.strip()]
        if len(parts) <= 1:
            parts = [p.strip() for p in split_at(txt, cut_positions(txt, semi="any"))
                     if p.strip()]
        if len(parts) <= 1:
            # last resort: break at an em dash clause boundary (keep the dash left)
            bounds = [m.end() for m in re.finditer(" — ", txt)]
            if bounds:
                parts = [p.strip() for p in split_at(txt, bounds) if p.strip()]
        if len(parts) <= 1:
            out.append((lvl, txt))
            continue
        for k, p in enumerate(parts):
            out.append((lvl if k == 0 else min(lvl + 1, 3), p))
    return out


# --------------------------------------------------------------------------- #
# entry parsing / rendering
# --------------------------------------------------------------------------- #
def parse_entry(block):
    title = block[0]
    secs = {}
    cur = None
    for line in block[1:]:
        m = MARK_RE.match(line)
        if m:
            key = m.group(1)
            qual = m.group(3) or ""
            colon = m.group(4) or "："
            inline = m.group(5) or ""
            cur = {"qual": qual, "colon": colon,
                   "lines": ([inline] if inline.strip() else [])}
            secs[key] = cur
        elif cur is not None:
            cur["lines"].append(line)
    return title, secs


def render_entry(block):
    title, secs = parse_entry(block)
    out = [title, ""]

    # 一、考过
    body = "\n".join(secs["①"]["lines"]).strip()
    out.append("**" + NEW_NAME["①"] + secs["①"]["qual"] + "**" + secs["①"]["colon"])
    for lvl, txt in split_long(render_sec1(body)):
        out.append(("  " * lvl) + "- " + txt)

    # 二、可抄英文答案
    out += ["", "---", "", ""]
    out.append("**" + NEW_NAME["②"] + secs["②"]["qual"] + "**" + secs["②"]["colon"])
    out += flatten_sec2(render_sec2(secs["②"]["lines"]))

    # 三、为什么
    out += ["", "---", "", ""]
    out.append("**" + NEW_NAME["③"] + secs["③"]["qual"] + "**" + secs["③"]["colon"])
    out += render_sec3(secs["③"]["lines"])

    # 四、背 or 懂
    out += ["", ""]
    body4 = " ".join(x.strip() for x in secs["④"]["lines"]).strip()
    out.append("**" + NEW_NAME["④"] + secs["④"]["qual"] + "**" + secs["④"]["colon"] + body4)

    # 五、cheatsheet
    out += [""]
    out.append("**" + NEW_NAME["⑤"] + secs["⑤"]["qual"] + "**" + secs["⑤"]["colon"])
    body5 = " ".join(x.strip() for x in secs["⑤"]["lines"]).strip()
    out += render_sec5(body5)

    out += [""]
    return out


# --------------------------------------------------------------------------- #
# header legend
# --------------------------------------------------------------------------- #
LEGEND = [("① 考过", "一、考过"),
          ("② 可抄英文答案", "二、 可抄英文答案"),
          ("③ 为什么", "三、为什么"),
          ("④ 背 or 懂", "四、背 or 懂"),
          ("④ 背/懂", "四、背 or 懂"),
          ("⑤ cheatsheet", "五、cheatsheet")]


def fix_legend(lines):
    out = []
    for l in lines:
        for a, b in LEGEND:
            if a in l:
                l = l.replace(a, b)
        out.append(l)
    return out


# --------------------------------------------------------------------------- #
# file transform
# --------------------------------------------------------------------------- #
def transform_text(text):
    lines = text.split("\n")

    tail_i = next(i for i, l in enumerate(lines) if l.startswith("## cheatsheet 汇总"))
    head, tail = lines[:tail_i], lines[tail_i:]

    out = []
    i = 0
    while i < len(head):
        l = head[i]
        if l.startswith("### 条目"):
            j = i + 1
            while j < len(head) and not (head[j].startswith("### 条目")
                                         or head[j].startswith("## ")):
                j += 1
            out += render_entry(head[i:j])
            i = j
        else:
            out.append(l)
            i += 1

    out = fix_legend(out)
    return "\n".join(out + tail)


def transform(name):
    """Rewrite one framework file from its snapshot (so this is idempotent)."""
    snap = os.path.join(ROOT, ".qwen", "tmp", "format_snapshot", name)
    path = os.path.join(QD, name)
    text = io.open(snap, encoding="utf-8").read()
    new = transform_text(text)
    io.open(path, "w", encoding="utf-8", newline="").write(new)
    return len(new.split("\n"))


if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1 and sys.argv[1] == "--preview":
        snap = os.path.join(ROOT, ".qwen", "tmp", "format_snapshot")
        outd = os.path.join(ROOT, ".qwen", "tmp", "batch_preview")
        os.makedirs(outd, exist_ok=True)
        for name in FILES:
            text = io.open(os.path.join(snap, name), encoding="utf-8").read()
            new = transform_text(text)
            io.open(os.path.join(outd, name), "w", encoding="utf-8", newline="").write(new)
            print("preview %-28s old=%d new=%d"
                  % (name, len(text.split("\n")), len(new.split("\n"))))
    else:
        for name in FILES:
            print("rewritten %-28s lines=%d" % (name, transform(name)))
