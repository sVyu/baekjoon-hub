N, K = map(int, input().split())
ns = list(map(int, input().split()))

now = sum(ns[:K])
ans = now

for i in range(N-K):
    now = now - ns[i] + ns[i+K]
    ans = max(ans, now)
print(ans)