import sys
input = sys.stdin.readline

INF = int(1e2)
N = int(input())
g = [[INF]*(N+1) for _ in range(N+1)]
a, b = map(int, input().split())

for x in range(1, N+1):
    g[x][x] = 0

while a != -1 and b != -1:
    g[a][b] = 1
    g[b][a] = 1
    a, b = map(int, input().split())
# print(g)

for k in range(1, N+1):
    for a in range(1, N+1):
        for b in range(1, N+1):
            g[a][b] = min(g[a][b], g[a][k]+g[k][b])

min_max_val, ans = 100, []
for x in range(1, N+1):
    tmp_max_val = max(g[x][1:])
    if min_max_val == tmp_max_val:
        ans.append(x)
    elif min_max_val > tmp_max_val:
        min_max_val = tmp_max_val
        ans = [x]

print(min_max_val, len(ans))
print(*ans)