import sys
input = sys.stdin.readline

N, K = map(int, input().split())
ds = [int(input()) for _ in range(N)]
visited = [False]*N

ans = -1
cnt, v = 0, 0

while v != K and not visited[v]:
    cnt += 1
    visited[v] = True
    v = ds[v]
    if v == K:
        ans = cnt

print(ans)