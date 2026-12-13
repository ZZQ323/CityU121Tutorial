import os, struct

root = r"D:\Projects\one2oneTutorial\cityU\EE5415\期末考试\slide_images"
total = 0
for d in sorted(os.listdir(root)):
    c = os.path.join(root, d, "code")
    if not os.path.isdir(c):
        continue
    files = sorted(os.listdir(c))
    for f in files:
        p = os.path.join(c, f)
        with open(p, "rb") as fh:
            b = fh.read(33)
        w, h = struct.unpack(">II", b[16:24])
        total += 1
        print(f"{d}|{f}|{w}x{h}|{os.path.getsize(p)//1024}KB")
    if not files:
        print(f"{d}|(EMPTY)|-|-")
print("total", total)
