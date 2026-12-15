import io, re, sys
sys.stdout = io.TextI_Wrapper = sys.stdout
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

p = r"D:\Projects\one2oneTutorial\cityU\CS5285\cheatSheet\CS5285_期末考场速查_v2.html"
h = io.open(p, encoding="utf-8").read()

# 1) bump body 9.5 -> 10pt (and the matching sizes)
bump = [
    ("font-size: 9.5pt; line-height: 1.06;", "font-size: 10pt; line-height: 1.06;"),
    ('pre { font-family: Consolas, "Courier New", monospace; font-size: 9.5pt;',
     'pre { font-family: Consolas, "Courier New", monospace; font-size: 10pt;'),
    ("h2 { font-size: 10.2pt;", "h2 { font-size: 10.6pt;"),
    ("h3 { font-size: 9.8pt;", "h3 { font-size: 10pt;"),
    (".how { font-size: 9.2pt;", ".how { font-size: 9.6pt;"),
    (".foot { font-size: 9pt;", ".foot { font-size: 9.2pt;"),
    (".tag { font-size: 9pt;", ".tag { font-size: 9.2pt;"),
]
miss = 0
for a, b in bump:
    if a in h:
        h = h.replace(a, b)
    else:
        miss += 1
        print("MISS typo:", a[:60])

# 2) keep each section header together with its HOW-TO-ANSWER box
h = h.replace(".tag { font-size: 9.2pt; color: #666; }",
              ".tag { font-size: 9.2pt; color: #666; }\n  .hd { break-inside: avoid; }")
h = re.sub(r'(<h2>.*?</h2>\s*\n\s*<div class="how">.*?</div>)',
           r'<div class="hd">\1</div>', h, flags=re.S)

io.open(p, "w", encoding="utf-8").write(h)
print("typo misses:", miss, "| hd wrappers:", h.count('class="hd"'))
