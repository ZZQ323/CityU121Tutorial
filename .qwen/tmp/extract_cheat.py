import io, os, re, sys
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

QD = r"D:\Projects\one2oneTutorial\cityU\CS5285\QuestionTypes"
files = [
    "认证协议答题框架.md",
    "块模式答题框架.md",
    "网络协议安全答题框架.md",
    "计算机安全答题框架.md",
    "密钥管理答题框架.md",
    "无线与计算扫尾答题框架.md",
]
out = []
for f in files:
    text = io.open(os.path.join(QD, f), encoding="utf-8").read()
    m = re.search(r"^##\s*cheatsheet\s*汇总.*$", text, re.M)
    out.append("=" * 78)
    out.append("### " + f)
    out.append("=" * 78)
    if not m:
        out.append("(no cheatsheet section)")
        continue
    rest = text[m.start():]
    nxt = re.search(r"^##\s", rest[len(m.group(0)):], re.M)
    body = rest[: len(m.group(0)) + nxt.start()] if nxt else rest
    out.append(body.rstrip())
    out.append("")
path = r"D:\Projects\one2oneTutorial\.qwen\tmp\cheat_blocks.txt"
io.open(path, "w", encoding="utf-8").write("\n".join(out))
print("wrote", path, sum(len(x) for x in out), "chars")
