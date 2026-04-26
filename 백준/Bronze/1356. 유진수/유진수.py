def cals(ns):
    val = 1
    for n in ns:
        val *= n
    return val

ns = list(map(int, input()))
pos = False

for i in range(1, len(ns)):
    if cals(ns[:i]) == cals(ns[i:]):
        pos = True
        break

print("YES" if pos else "NO")