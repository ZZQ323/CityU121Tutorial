# -*- coding: utf-8 -*-
"""Fresh recheck (this turn): structure counts, batch6 backfill, git state, goal records."""
import io, os, re, json, subprocess, datetime

ROOT = r"D:\Projects\one2oneTutorial"
QT = os.path.join(ROOT, r"cityU\CS5285\QuestionTypes")
SESSION = r"C:\Users\admin\.qwen\projects\d--projects-one2onetutorial\chats\1f539454-cdb5-42e7-b7fb-de2206247878.jsonl"

FILES = [
    "\u8ba4\u8bc1\u534f\u8bae\u7b54\u9898\u6846\u67b6.md",
    "\u5757\u6a21\u5f0f\u7b54\u9898\u6846\u67b6.md",
    "\u7f51\u7edc\u534f\u8bae\u5b89\u5168\u7b54\u9898\u6846\u67b6.md",
    "\u8ba1\u7b97\u673a\u5b89\u5168\u7b54\u9898\u6846\u67b6.md",
    "\u5bc6\u94a5\u7ba1\u7406\u7b54\u9898\u6846\u67b6.md",
    "\u65e0\u7ebf\u4e0e\u8ba1\u7b97\u626b\u5c3e\u7b54\u9898\u6846\u67b6.md",
]

A_ENTRY = "### \u6761\u76ee"
A_S1 = "**\u2460 \u8003\u8fc7**"
A_S2 = "**\u2461 \u53ef\u6284\u82f1\u6587\u7b54\u6848"
A_S3 = "**\u2462 \u4e3a\u4ec0\u4e48**"
A_S4 = "**\u2463 \u80cc or \u61c2**"
A_S5 = "**\u2464 cheatsheet**"
KG = A_S1 + "\uff1a\u3010\u8003\u8fc7\u3011"
HKN = A_S1 + "\uff1a\u3010\u5f88\u53ef\u80fd\u8003\u3011"


def asc(s):
    return s.encode("ascii", "backslashreplace").decode()


print("== [A] structure recheck (fresh, this turn) ==")
total_entries = 0
for i, fn in enumerate(FILES, 1):
    p = os.path.join(QT, fn)
    with io.open(p, "r", encoding="utf-8") as f:
        lines = f.read().split("\n")
    n_e = sum(1 for l in lines if l.startswith(A_ENTRY))
    n1 = sum(1 for l in lines if l.startswith(A_S1))
    n2 = sum(1 for l in lines if l.startswith(A_S2))
    n3 = sum(1 for l in lines if l.startswith(A_S3))
    n4 = sum(1 for l in lines if l.startswith(A_S4))
    n5 = sum(1 for l in lines if l.startswith(A_S5))
    kg = [k for k, l in enumerate(lines, 1) if l.startswith(KG)]
    hkn = [k for k, l in enumerate(lines, 1) if l.startswith(HKN)]
    noquote = [k for k in kg if '"' not in lines[k - 1]]
    order = "n/a"
    if kg and hkn:
        order = "ok" if max(kg) < min(hkn) else "VIOLATION"
    cheat = sum(1 for l in lines if "cheatsheet \u6c47\u603b" in l)
    duizhao = sum(1 for l in lines if "\u5bf9\u7167" in l)
    cover = sum(1 for l in lines if "\u771f\u9898\u8986\u76d6" in l)
    total_entries += n_e
    print("F%d entries=%d s1=%d s2=%d s3=%d s4=%d s5=%d equal=%s | kg=%d hkn=%d sum=%d tags_ok=%s | "
          "noquote=%d | order=%s | cheat=%d map=%d cover=%d"
          % (i, n_e, n1, n2, n3, n4, n5, n_e == n2 == n3 == n4 == n5,
             len(kg), len(hkn), len(kg) + len(hkn), len(kg) + len(hkn) == n_e,
             len(noquote), order, cheat, duizhao, cover))
print("TOTAL entries=%d" % total_entries)

print("")
print("== [B] batch6 backfilled entries (5/8/9/10/12/13/14/19) ==")
p6 = os.path.join(QT, FILES[5])
with io.open(p6, "r", encoding="utf-8") as f:
    l6 = f.read().split("\n")
idx = [k for k, l in enumerate(l6) if l.startswith(A_ENTRY)]
idx.append(len(l6))
for k in range(len(idx) - 1):
    a, b = idx[k], idx[k + 1]
    m = re.match(r"### \u6761\u76ee (\d+)", l6[a])
    if not m:
        continue
    num = int(m.group(1))
    if num not in (5, 8, 9, 10, 12, 13, 14, 19):
        continue
    s1 = ""
    for l in l6[a:b]:
        if l.startswith(A_S1):
            s1 = l
            break
    q = ('"' in s1) or ("\u201c" in s1)
    bold = "**" in s1
    print("  entry %-2d L%-4d quote=%s bold=%s len=%d" % (num, a + 1, q, bold, len(s1)))

print("")
print("== [C] git porcelain (fresh, this turn) ==")
pr = subprocess.run(["git", "status", "--porcelain"], cwd=ROOT,
                    capture_output=True, text=True, encoding="utf-8", errors="replace")
rows = [l for l in pr.stdout.split("\n") if l.strip()]
mod = [l for l in rows if not l.startswith("??")]
unt = [l for l in rows if l.startswith("??")]
print("modified/other=%d untracked=%d" % (len(mod), len(unt)))
for l in mod:
    print("  MOD %s" % asc(l[3:]))
tmp_cnt = 0
new_cnt = 0
for l in unt:
    rel = l[3:].strip().strip('"')
    full = os.path.join(ROOT, rel.replace("/", os.sep))
    mt = ""
    if os.path.exists(full):
        mt = datetime.datetime.fromtimestamp(os.path.getmtime(full)).strftime("%Y-%m-%d %H:%M:%S")
        if rel.startswith(".qwen/tmp/"):
            tmp_cnt += 1
            if mt >= "2026-12-13 18:14":
                new_cnt += 1
    print("  UNT %s  %s" % (mt, asc(rel)))
print("untracked under .qwen/tmp=%d ; of those mtime>=18:14 (this goal's turns)=%d ; other untracked=%d"
      % (tmp_cnt, new_cnt, len(unt) - tmp_cnt))

print("")
print("== [D] goal_state records in session (fresh, this turn) ==")
with io.open(SESSION, "r", encoding="utf-8", errors="replace") as f:
    for ln, line in enumerate(f, 1):
        if '"goal_state"' not in line:
            continue
        try:
            rec = json.loads(line)
        except Exception:
            continue
        sp = rec.get("systemPayload", {})
        g = sp.get("snapshot", {}).get("goal", {})
        print("  L%-6d %s cause=%-15s goalId=%s status=%s"
              % (ln, rec.get("timestamp", ""), sp.get("cause"), g.get("goalId"), g.get("status")))
