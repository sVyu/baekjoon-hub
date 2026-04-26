N, L = map(int, input().split())
ns = list(map(int, input().split()))

ans, now = 0, 0
for i in range(N):
    now += ns[i]
    if i >= L:
        now -= ns[i-L]

    if 129 <= now <= 138:
        ans += 1

print(ans)