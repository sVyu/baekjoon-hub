N, M = map(int, input().split())
ans = [0]*(N+1)
for _ in range(M):
    i, j, k = map(int, input().split())
    for idx in range(i, j+1):
        ans[idx] = k
print(*ans[1:])