N, M = map(int, input().split())
hs = [0] + list(map(int, input().split()))
plus = [0]*(N+2)

for _ in range(M):
    a, b, k = map(int, input().split())
    plus[a] += k
    plus[b+1] -= k

now = 0
for i in range(1, N+1):
    now += plus[i]
    print(hs[i] + now, end=' ')