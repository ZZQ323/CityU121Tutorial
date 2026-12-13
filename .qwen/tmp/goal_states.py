# -*- coding: utf-8 -*-
import io, os, json

p = r"C:\Users\admin\.qwen\projects\d--projects-one2onetutorial\chats\1f539454-cdb5-42e7-b7fb-de2206247878.jsonl"

out = io.StringIO()
w = out.write

with io.open(p, "r", encoding="utf-8", errors="replace") as f:
    for ln, line in enumerate(f, 1):
        if '"goal_state"' not in line and '"update_goal"' not in line and '"propose_goal"' not in line:
            continue
        try:
            rec = json.loads(line)
        except Exception:
            continue

        sub = rec.get("subtype")
        ts = rec.get("timestamp", "")
        if sub == "goal_state":
            sp = rec.get("systemPayload", {})
            snap = sp.get("snapshot", {})
            g = snap.get("goal", {})
            w("L%-6d %s goal_state cause=%s status=%s goalId=%s turnCount=%s\n"
              % (ln, ts, sp.get("cause"), g.get("status"), g.get("goalId"),
                 g.get("turnCount")))
            obj = g.get("objective", "")
            w("        objective: %s\n" % obj[:160].replace("\n", " "))
            for k in ("verification", "verdict", "feedback", "lastVerdict", "verificationFeedback"):
                if k in snap or k in g:
                    w("        %s: %s\n" % (k, str(snap.get(k, g.get(k)))[:400]))
        else:
            msg = rec.get("message", {})
            parts = msg.get("parts", []) if isinstance(msg, dict) else []
            for part in parts:
                if isinstance(part, dict):
                    fc = part.get("functionCall")
                    if fc and fc.get("name") in ("update_goal", "propose_goal"):
                        w("L%-6d %s CALL %s args=%s\n"
                          % (ln, ts, fc.get("name"),
                             json.dumps(fc.get("args", {}), ensure_ascii=False)[:300]))
                    fr = part.get("functionResponse")
                    if fr and fr.get("name") in ("update_goal", "propose_goal"):
                        resp = fr.get("response", {})
                        w("L%-6d %s RESP %s %s\n"
                          % (ln, ts, fr.get("name"),
                             json.dumps(resp, ensure_ascii=False)[:600]))

with io.open(r"D:\Projects\one2oneTutorial\.qwen\tmp\goal_states.txt",
             "w", encoding="utf-8") as fo:
    fo.write(out.getvalue())
print("ok")
