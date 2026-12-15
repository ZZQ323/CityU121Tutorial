import glob, re, io, sys
sys.stdout.reconfigure(encoding="utf-8")
KEY = sys.argv[1] if len(sys.argv) > 1 else ""
for f in sorted(glob.glob(r"D:\Projects\one2oneTutorial\cityU\CS5285\QuestionTypes\*.md")):
    t = io.open(f, encoding="utf-8").read()
    hs = [m.start() for m in re.finditer(r"^### ", t, re.M)]
    for i, s in enumerate(hs):
        e = hs[i + 1] if i + 1 < len(hs) else len(t)
        seg = t[s:e]
        title = seg.split("\n")[0][:70]
        prov = [re.sub(r"\s+", " ", l)[:160] for l in seg.split("\n") if "\u3010\u8003\u8fc7\u3011" in l]
        if not prov:
            continue
        if KEY and KEY not in title and not any(KEY in p for p in prov):
            continue
        print("\u2022 " + title)
        for p in prov:
            print("    - " + p)
