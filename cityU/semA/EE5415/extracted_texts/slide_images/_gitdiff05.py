import subprocess

repo = r"D:\Projects\one2oneTutorial"
path = "cityU/EE5415/期末考试/05_考点问答全集.md"

num = subprocess.run(["git", "-C", repo, "diff", "--numstat", "--", path],
                     capture_output=True, text=True, encoding="utf-8", errors="replace")
print("numstat:", num.stdout.strip(), num.stderr.strip())

d = subprocess.run(["git", "-C", repo, "diff", "-U0", "--", path],
                   capture_output=True, text=True, encoding="utf-8", errors="replace")
out = d.stdout.splitlines()
added = [l for l in out if l.startswith("+") and not l.startswith("+++")]
deleted = [l for l in out if l.startswith("-") and not l.startswith("---")]
hunks = [l for l in out if l.startswith("@@")]
print("added lines:", len(added), "| deleted lines:", len(deleted))
print("hunk headers:")
for h in hunks:
    print("  ", h)
print("deleted lines (full text):")
for l in deleted:
    print("  ", l[:160])
print("first 3 added lines:")
for l in added[:3]:
    print("  ", l[:160])
