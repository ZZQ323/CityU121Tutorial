# -*- coding: utf-8 -*-
"""Detail of the two tool_call records at the end of the old goal turn."""
import io, json

SESSION = r"C:\Users\admin\.qwen\projects\d--projects-one2onetutorial\chats\1f539454-cdb5-42e7-b7fb-de2206247878.jsonl"
TARGET = {2852, 2855, 2859, 2860, 2862, 2863}

def ascii_safe(s, n=400):
    s = s.replace("\n", " ")
    return s[:n].encode("ascii", "backslashreplace").decode()

with io.open(SESSION, "r", encoding="utf-8", errors="replace") as f:
    for ln, line in enumerate(f, 1):
        if ln not in TARGET:
            continue
        try:
            rec = json.loads(line)
        except Exception:
            print("L%d unparsable" % ln)
            continue
        print("=== L%d %s provenance=%s subtype=%s"
              % (ln, rec.get("timestamp", ""), rec.get("provenance"),
                 rec.get("subtype")))
        msg = rec.get("message")
        if isinstance(msg, dict):
            for part in msg.get("parts", []):
                if not isinstance(part, dict):
                    continue
                if "functionCall" in part:
                    fc = part["functionCall"]
                    print("   CALL name=%s" % fc.get("name"))
                    print("   args=%s" % ascii_safe(json.dumps(fc.get("args", {}), ensure_ascii=False), 500))
                elif "functionResponse" in part:
                    fr = part["functionResponse"]
                    print("   RESP name=%s" % fr.get("name"))
                    print("   resp=%s" % ascii_safe(json.dumps(fr.get("response", {}), ensure_ascii=False), 500))
                elif "text" in part:
                    t = part["text"]
                    if t.strip():
                        print("   TEXT=%s" % ascii_safe(t, 300))
        sp = rec.get("systemPayload")
        if sp:
            g = sp.get("snapshot", {}).get("goal", {})
            print("   goal_state cause=%s status=%s goalId=%s"
                  % (sp.get("cause"), g.get("status"), g.get("goalId")))
