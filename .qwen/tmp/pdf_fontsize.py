import re, zlib, io, sys
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

path = r"D:\Projects\one2oneTutorial\cityU\CS5285\cheatSheet\CS5285_期末考场速查_v2.pdf"
data = open(path, 'rb').read()
print("size", len(data))

blocks = re.findall(rb"stream\r?\n(.*?)endstream", data, re.S)
print("stream blocks:", len(blocks))

sizes = {}
found = 0
for b in blocks:
    raw = b
    try:
        raw = zlib.decompress(b)
    except Exception:
        pass
    hits = re.findall(rb"/([A-Za-z0-9#+.-]+)\s+([\d.]+)\s+Tf", raw)
    if hits:
        found += 1
    for name, sz in hits:
        key = (name.decode('latin-1'), float(sz))
        sizes[key] = sizes.get(key, 0) + 1

print("blocks with Tf:", found)
for k, v in sorted(sizes.items(), key=lambda x: -x[1]):
    print("font=%-10s size=%-7s count=%d" % (k[0], k[1], v))
