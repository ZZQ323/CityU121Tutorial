# -*- coding: utf-8 -*-
"""Compact ASCII-only evidence dump for the status check."""
import io, os, re, json, time, datetime

ROOT = r"D:\Projects\one2oneTutorial"
SESSION = r"C:\Users\admin\.qwen\projects\d--projects-one2onetutorial\chats\1f539454-cdb5-42e7-b7fb-de2206247878.jsonl"

def out(s):
    print(s)

# ---------- 1. update_goal occurrences in this session ----------
rows = []
goal_states = []
with io.open(SESSION, "r", encoding="utf-8", errors="replace") as f:
    for ln, line in enumerate(f, 1):
        if "update_goal" in line:
            ts = ""
            gid = ""
            m = re.search(r'"timestamp":"([^"]+)"', line)
            if m:
                ts = m.group(1)
            m2 = re.search(r'"goalId":"([^"]+)"', line)
            if m2:
                gid = m2.group(1)
            m3 = re.search(r'"provenance":"([^"]+)"', line)
            prov = m3.group(1) if m3 else "?"
            rows.append((ln, ts, gid, prov))
        if '"goal_state"' in line:
            try:
                rec = json.loads(line)
            except Exception:
                continue
            sp = rec.get("systemPayload", {})
            g = sp.get("snapshot", {}).get("goal", {})
            goal_states.append((ln, rec.get("timestamp", ""), sp.get("cause"),
                                g.get("goalId"), g.get("status")))

out("== [1] lines in session jsonl containing 'update_goal' ==")
out("count=%d" % len(rows))
for r in rows:
    out("  L%-6d %s goalId=%s provenance=%s" % r)

out("")
out("== [2] goal_state records (cause / goalId / status) ==")
for ln, ts, cause, gid, st in goal_states:
    out("  L%-6d %s cause=%-14s goalId=%s status=%s" % (ln, ts, cause, gid, st))

# ---------- 3. mtimes ----------
out("")
out("== [3] mtimes (local) of modified / untracked paths ==")
paths = [
    r"cityU\CS5285\QuestionTypes\认证协议答题框架.md",
    r"cityU\CS5285\QuestionTypes\块模式答题框架.md",
    r"cityU\CS5285\QuestionTypes\网络协议安全答题框架.md",
    r"cityU\CS5285\QuestionTypes\计算机安全答题框架.md",
    r"cityU\CS5285\QuestionTypes\密钥管理答题框架.md",
    r"cityU\CS5285\QuestionTypes\无线与计算扫尾答题框架.md",
    r"cityU\EE5415\.pass_all_exams\state.json",
    r"cityU\EE5415\期末考试\01_复习方案与打印清单.md",
    r"cityU\EE5415\期末考试\05_考点问答全集.md",
    r".qwen\tmp\coverage_check.py",
    r".qwen\tmp\docx1_extracted.txt",
    r".qwen\tmp\docx2_extracted.txt",
    r".qwen\tmp\extract_docx.py",
    r".qwen\tmp\verify_frameworks.py",
    r".qwen\tmp\final_check.py",
]
for rel in paths:
    p = os.path.join(ROOT, rel)
    if not os.path.exists(p):
        out("  MISSING  %s" % rel)
        continue
    mt = os.path.getmtime(p)
    dt = datetime.datetime.fromtimestamp(mt)
    out("  %s  %s" % (dt.strftime("%Y-%m-%d %H:%M:%S"), rel.encode("ascii", "backslashreplace").decode()))

out("")
out("== [4] other-session goal objectives mentioning EE5415 ==")
OTHER = r"C:\Users\admin\.qwen\projects\d--projects-one2onetutorial\chats\d90b87a1-1c8a-4141-9f9e-63c290952db4.jsonl"
if os.path.exists(OTHER):
    with io.open(OTHER, "r", encoding="utf-8", errors="replace") as f:
        for ln, line in enumerate(f, 1):
            if '"goal_state"' in line and '"create"' in line:
                try:
                    rec = json.loads(line)
                except Exception:
                    continue
                g = rec.get("systemPayload", {}).get("snapshot", {}).get("goal", {})
                obj = g.get("objective", "")
                ascii_bits = re.findall(r"[ -~]{8,}", obj)
                out("  L%-6d %s goalId=%s" % (ln, rec.get("timestamp", ""), g.get("goalId")))
                for b in ascii_bits[:6]:
                    out("      %s" % b)
                break
else:
    out("  (other session file not found)")
