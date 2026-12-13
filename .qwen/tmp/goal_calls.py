# -*- coding: utf-8 -*-
"""Exact parse: real update_goal / propose_goal tool calls in this session."""
import io, json

SESSION = r"C:\Users\admin\.qwen\projects\d--projects-one2onetutorial\chats\1f539454-cdb5-42e7-b7fb-de2206247878.jsonl"

calls = []
resps = []
with io.open(SESSION, "r", encoding="utf-8", errors="replace") as f:
    for ln, line in enumerate(f, 1):
        if "update_goal" not in line and "propose_goal" not in line:
            continue
        try:
            rec = json.loads(line)
        except Exception:
            continue
        msg = rec.get("message")
        if not isinstance(msg, dict):
            continue
        for part in msg.get("parts", []):
            if not isinstance(part, dict):
                continue
            fc = part.get("functionCall")
            if fc and fc.get("name") in ("update_goal", "propose_goal"):
                calls.append((ln, rec.get("timestamp", ""),
                              rec.get("goalContext", {}).get("goalId", ""),
                              fc.get("name"),
                              json.dumps(fc.get("args", {}), ensure_ascii=False)[:200]))
            fr = part.get("functionResponse")
            if fr and fr.get("name") in ("update_goal", "propose_goal"):
                resps.append((ln, rec.get("timestamp", ""),
                              rec.get("goalContext", {}).get("goalId", ""),
                              fr.get("name"),
                              json.dumps(fr.get("response", {}), ensure_ascii=False)[:260]))

print("== real functionCall records named update_goal/propose_goal ==")
print("count=%d" % len(calls))
for c in calls:
    print("  L%-6d %s goalId=%s name=%s args=%s" % c)

print("")
print("== real functionResponse records named update_goal/propose_goal ==")
print("count=%d" % len(resps))
for r in resps:
    print("  L%-6d %s goalId=%s name=%s resp=%s" % r)

# how the literal string appears in the old-goal window (context class)
print("")
print("== context of 'update_goal' string hits, old-goal window (before 10:14) ==")
with io.open(SESSION, "r", encoding="utf-8", errors="replace") as f:
    for ln, line in enumerate(f, 1):
        if "update_goal" not in line:
            continue
        try:
            rec = json.loads(line)
        except Exception:
            continue
        ts = rec.get("timestamp", "")
        if ts >= "2026-12-13T10:14":
            continue
        msg = rec.get("message")
        kind = rec.get("provenance", "?")
        where = []
        if isinstance(msg, dict):
            for part in msg.get("parts", []):
                if isinstance(part, dict):
                    if "functionCall" in part:
                        where.append("functionCall:" + str(part["functionCall"].get("name")))
                    elif "functionResponse" in part:
                        where.append("functionResponse:" + str(part["functionResponse"].get("name")))
                    elif "text" in part:
                        t = part["text"]
                        i = t.find("update_goal")
                        where.append("text@%d:...%s..." % (i, t[max(0, i - 40):i + 40].replace("\n", " ")))
        if not where:
            where.append("no-parts")
        print("  L%-6d %s prov=%s %s" % (ln, ts, kind, " | ".join(where)[:220]))
