ans = []
for i in range(5):
    name = list(input().split("-"))
    checks = False
    for n in name:
        if "FBI" in n:
            checks = True
            break

    if checks:
        ans.append(i + 1)

print(*ans) if ans else print("HE GOT AWAY!")