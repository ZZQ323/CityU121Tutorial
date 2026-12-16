import re
import sys
from pathlib import Path

TASKS = Path(r"D:\Projects\one2oneTutorial\cityU\CS5285\final\tasks")
CODES = ["1314A", "2020A", "1112A", "1011A", "0910A", "0809A", "0708A", "0304B", "0102B"]
ID_RE = re.compile(r"Q\d+(?:\([a-z]\)|\([ivx]+\))*")
CJK = re.compile(r"[\u4e00-\u9fff]")
ALNUM = re.compile(r"[A-Za-z]")  # language ratio: Chinese chars vs Latin letters (digits/formulas excluded)


def cjk_ratio(text: str) -> float:
    text = re.sub(r"```.*?```", "", text, flags=re.S)  # ignore code blocks
    c = len(CJK.findall(text))
    a = len(ALNUM.findall(text))
    if c + a == 0:
        return 0.0
    return c / (c + a)


def split_sections(body: str):
    """Split a question block into {section_name: text} using '### ' headers."""
    parts = re.split(r"^### ", body, flags=re.M)
    out = {}
    for part in parts[1:]:
        name, _, rest = part.partition("\n")
        out[name.strip()] = rest
    return out


def parse_file(path: Path):
    text = path.read_text(encoding="utf-8")
    m = re.search(r"题目清单：(.+)", text)
    listed = ID_RE.findall(m.group(1)) if m else []
    blocks = {}
    for mm in re.finditer(r"^## (Q\d+(?:\([a-z]\)|\([ivx]+\))*)\s.*$", text, flags=re.M):
        start = mm.end()
        nxt = re.search(r"^## ", text[start:], flags=re.M)
        body = text[start: start + nxt.start()] if nxt else text[start:]
        foot = re.search(r"^---\s*$", body, flags=re.M)  # strip the file footer from the last block
        if foot:
            body = body[: foot.start()]
        blocks[mm.group(1)] = body
    return listed, blocks


def main() -> int:
    total = ok = bad = files = 0
    problems = []
    for code in CODES:
        path = TASKS / f"CS5285-{code}_答案.md"
        if not path.exists():
            problems.append(f"{path.name}: MISSING FILE")
            bad += 1
            continue
        files += 1
        listed, blocks = parse_file(path)
        f_ok = f_bad = 0
        seen = set()
        for qid in listed:
            total += 1
            if qid in seen:
                problems.append(f"{path.name}: {qid} duplicated in 题目清单")
                f_bad += 1
                continue
            seen.add(qid)
            if qid not in blocks:
                problems.append(f"{path.name}: {qid} listed but no '## {qid}' block")
                f_bad += 1
                continue
            sec = split_sections(blocks[qid])
            q = sec.get("题目", "").strip()
            a = sec.get("分析", "").strip()
            r = sec.get("回答", "").strip()
            if not q or not a or not r:
                problems.append(f"{path.name}: {qid} empty section (题目={bool(q)} 分析={bool(a)} 回答={bool(r)})")
                f_bad += 1
                continue
            ra = cjk_ratio(a)
            rr = cjk_ratio(r)
            if ra < 0.5:
                problems.append(f"{path.name}: {qid} 分析 CJK ratio {ra:.2f} < 0.50")
                f_bad += 1
                continue
            if rr > 0.10:
                problems.append(f"{path.name}: {qid} 回答 CJK ratio {rr:.2f} > 0.10")
                f_bad += 1
                continue
            f_ok += 1
        extra = [b for b in blocks if b not in seen]
        if extra:
            problems.append(f"{path.name}: blocks not in 题目清单: {extra}")
            f_bad += len(extra)
        ok += f_ok
        bad += f_bad
        print(f"{path.name}: QUESTIONS={len(listed)} OK={f_ok} BAD={f_bad}")
    for p in problems:
        print("  - " + p)
    print(f"FILES={files} QUESTIONS={total} OK={ok} BAD={bad}")
    return 0 if (files == 9 and bad == 0) else 1


if __name__ == "__main__":
    sys.exit(main())
