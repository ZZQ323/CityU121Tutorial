# -*- coding: utf-8 -*-
import io, json

p = r"C:\Users\admin\.qwen\projects\d--projects-one2onetutorial\chats\1f539454-cdb5-42e7-b7fb-de2206247878.jsonl"

out = io.StringIO()
w = out.write

raw_update = []
with io.open(p, "r", encoding="utf-8", errors="replace") as f:
    for ln, line in enumerate(f, 1):
        if "update_goal" in line:
            raw_update.append(ln)
        if '"goal_state"' in line:
            try:
                rec = json.loads(line)
            except Exception:
                continue
            sp = rec.get("systemPayload", {})
            g = sp.get("snapshot", {}).get("goal", {})
            if g.get("goalId") == "eb07cc28-7d1b-43c5-b277-d5592673be9a" and sp.get("cause") == "create":
                w("FULL OBJECTIVE of eb07cc28:\n")
                w(g.get("objective", "") + "\n")
                w("\n--- full snapshot keys: %s\n" % list(sp.get("snapshot", {}).keys()))
                w(json.dumps(sp.get("snapshot", {}), ensure_ascii=False)[:4000] + "\n")
                break

w("\nraw lines containing 'update_goal': %s\n" % raw_update[:20])
w("count=%d\n" % len(raw_update))

# show the tail records of the previous goal turn for any verdict text
with io.open(p, "r", encoding="utf-8", errors="replace") as f:
    for ln, line in enumerate(f, 1):
        if ln in (2862, 2863, 2893):
            w("\n=== L%d (first 1500 chars) ===\n%s\n" % (ln, line[:1500]))

with io.open(r"D:\Projects\one2oneTutorial\.qwen\tmp\goal_objective.txt",
             "w", encoding="utf-8") as fo:
    fo.write(out.getvalue())
print("ok")
