ans = 0
for _ in range(int(input())):
    a, b = 0, 0
    s = []
    for c in list(input()):
        if s and s[-1] == c:
            s.pop()
            continue
        s.append(c)
    if not s: ans += 1

print(ans)