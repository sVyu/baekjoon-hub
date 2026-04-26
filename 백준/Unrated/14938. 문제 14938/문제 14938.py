import sys
input = sys.stdin.readline

n, m, r = map(int, input().split())
t = list(map(int, input().split()))

INF = int(1e9)
g = [[INF] * (n+1) for _ in range(n+1)]

for _ in range(r):
    x, y, c = map(int, input().split())
    g[x][y] = min(g[x][y], c)
    g[y][x] = min(g[y][x], c)

for x in range(1, n+1):
    g[x][x] = 0

for k in range(1, n+1):
    for x in range(1, n+1):
        for y in range(1, n+1):
            g[x][y] = min(g[x][y], g[x][k] + g[k][y])

max_ans = 0
for x in range(1, n+1):
    # print(g[x][1:])
    ans = 0
    for y in range(1, n+1):
        if g[x][y] <= m:
            ans += t[y-1]
    max_ans = max(max_ans, ans)

print(max_ans)