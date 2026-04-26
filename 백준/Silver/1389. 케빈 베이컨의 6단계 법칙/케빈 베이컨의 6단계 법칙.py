import sys
input = sys.stdin.readline

INF = int(1e2)
N, M = map(int, input().split())
g = [[INF] * (N+1) for _ in range(N+1)]

for _ in range(M):
    a, b = map(int, input().split())
    g[a][b] = 1
    g[b][a] = 1

for a in range(1, N+1):
    g[a][a] = 0

for k in range(1, N+1):
    for x in range(1, N+1):
        for y in range(1, N+1):
            g[x][y] = min(g[x][y], g[x][k] + g[k][y])

min_total_val = int(1e4)
num = -1
for x in range(1, N+1):
    # print(g[x][1:])
    this_total_val = sum(g[x][1:])
    if min_total_val > this_total_val:
        min_total_val = this_total_val
        num = x

print(num)