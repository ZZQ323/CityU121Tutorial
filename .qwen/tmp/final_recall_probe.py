import re
import sys
from pathlib import Path

FILE = Path(r"D:\Projects\one2oneTutorial\cityU\CS5285\CS5285_Final_Questions.md")
STATUS = {"回忆", "不确定", "未回忆出"}

text = FILE.read_text(encoding="utf-8")
body, sep, _tail = text.partition("\n## 缺口与推测")

questions = re.findall(r"^## Question (\d+)", body, flags=re.M)
q_ok = questions == ["1", "2", "3", "4", "5"]

rows = [l for l in body.splitlines() if re.match(r"^\|\s*\d+\s*\|", l)]
bad_rows = []
for l in rows:
    cells = [c.strip() for c in l.strip().strip("|").split("|")]
    if len(cells) < 3 or cells[2] not in STATUS:
        bad_rows.append(cells[0] if cells else "?")

asked = len(re.findall(r"^### R\d+-Q\d+", body, flags=re.M))
gaps = body.count("未回忆出")
spec = body.count("推测")

ok = (
    bool(sep)
    and q_ok
    and len(rows) >= 19
    and not bad_rows
    and asked >= 1
    and gaps >= 4
    and spec == 0
)
print(
    f"QUESTIONS={len(questions)} ITEMS={len(rows)} ASKED={asked} "
    f"GAPS={gaps} SPEC_IN_BODY={spec} BAD_ROWS={len(bad_rows)} "
    + ("OK" if ok else "FAIL")
)
if bad_rows:
    print("BAD_ROW_INDEXES", ",".join(bad_rows))
sys.exit(0 if ok else 1)
