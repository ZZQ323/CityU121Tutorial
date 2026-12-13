# -*- coding: utf-8 -*-
import io, os, glob, json, re

d = r"C:\Users\admin\.qwen\projects\d--projects-one2onetutorial\chats"
files = sorted(glob.glob(os.path.join(d, "*.jsonl")),
               key=os.path.getmtime, reverse=True)

out = io.StringIO()
w = out.write
w("chat files (newest first):\n")
for f in files[:12]:
    w("  %s  %d bytes\n" % (os.path.basename(f), os.path.getsize(f)))

pat = re.compile(r"readyForVerification|proposalRecorded|\"goalId\"|goalVerdict|verifier", re.I)

for f in files[:12]:
    hits = []
    with io.open(f, "r", encoding="utf-8", errors="replace") as fh:
        for ln, line in enumerate(fh, 1):
            if pat.search(line):
                hits.append((ln, line))
    if not hits:
        continue
    w("\n=== %s : %d matching lines\n" % (os.path.basename(f), len(hits)))
    for ln, line in hits[-14:]:
        # print short excerpts around each match
        for m in pat.finditer(line):
            s = max(0, m.start() - 120)
            e = min(len(line), m.end() + 200)
            w("  L%d: ...%s...\n" % (ln, line[s:e].replace("\\n", " ")))
            break

with io.open(r"D:\Projects\one2oneTutorial\.qwen\tmp\goal_trace.txt",
             "w", encoding="utf-8") as fo:
    fo.write(out.getvalue())
print("ok")
