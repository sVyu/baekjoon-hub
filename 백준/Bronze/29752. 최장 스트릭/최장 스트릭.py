N = int(input())
ns = list(map(int, input().split()))

ans = 0
now = 0
for n in ns:
    if n:
        now += 1
        ans = max(ans, now)
    else:
        now = 0

print(ans)