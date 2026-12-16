p = 2357
A = 1430
e = 1751
v = A
i = 1
sq = []
while i <= e:
    sq.append((i, v))
    v = v * v % p
    i *= 2
print("all squares:", sq)
sel = [(i, x) for i, x in sq if e & i]
print("selected:", sel)
r = 1
for i, x in sel:
    r = r * x % p
print("A^x =", r, "inverse =", pow(r, -1, p), "M =", 697 * pow(r, -1, p) % p)
