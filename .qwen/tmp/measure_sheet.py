import io, re, sys
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

path = r"D:\Projects\one2oneTutorial\cityU\CS5285\cheatSheet\CS5285_期末考场速查_v2.html"
html = io.open(path, encoding="utf-8").read()
html = re.sub(r"<style.*?</style>", "", html, flags=re.S)
html = re.sub(r"<!--.*?-->", "", html, flags=re.S)

# split on h2 boundaries
parts = re.split(r"(<h2>.*?</h2>)", html, flags=re.S)
total = 0
for i in range(1, len(parts), 2):
    head = re.sub(r"<[^>]+>", " ", parts[i])
    body = re.sub(r"<[^>]+>", " ", parts[i + 1])
    head = re.sub(r"\s+", " ", head).strip()
    body = re.sub(r"\s+", " ", body).strip()
    n = len(head) + len(body)
    total += n
    print("%-46s %5d chars" % (head[:46], n))

pre = sum(len(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", m)).strip())
          for m in re.findall(r"<pre>.*?</pre>", html, flags=re.S))
print("-" * 60)
print("sectioned total (excl. page bars): %d   [pre blocks inside sections]" % total)
print("total visible:", len(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", html)).strip()))
