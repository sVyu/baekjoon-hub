import sys
input = sys.stdin.readline

V, E = map(int, input().split())
INF = int(5e6)
dist = [[INF] * V for _ in range(V)]
# for i in range(V):
#     dist[i][i] = 0
# print("dist", dist)

for _ in range(E):
    a, b, c = map(int, input().split())
    dist[a - 1][b - 1] = c

for k in range(V):
    for m in range(V):
        for n in range(V):
            dist[k][n] = min(dist[k][n], dist[k][m] + dist[m][n])

ans = INF
for i in range(V):
    for j in range(V):
        ans = min(ans, dist[i][j] + dist[j][i])

print(ans if ans != INF else -1)