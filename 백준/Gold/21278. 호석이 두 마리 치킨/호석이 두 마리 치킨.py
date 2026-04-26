import sys
input = sys.stdin.readline

N, M = map(int, input().split())
INF = int(1e5)
g = [[INF]*(N+1) for _ in range(N+1)]

for x in range(N+1):
    g[x][x] = 0

for _ in range(M):
    a, b = map(int, input().split())
    g[a][b] = 1
    g[b][a] = 1

for k in range(1, N+1):
    for x in range(1, N+1):
        for y in range(1, N+1):
            g[x][y] = min(g[x][y], g[x][k]+g[k][y])

for x in range(N+1):
    g[x][x] = INF

# for x in range(N+1):
#     print(g[x])

min_val, ans_xys = INF, []
for a in range(1, N):
    for b in range(a+1, N+1):
        vals = [1]*(N+1) #
        vals[a] = 0; vals[b] = 0

        tsum = 0
        for x in range(1, N+1):
            if vals[x]:
                tsum += 2*min(g[x][a], g[x][b])
        # print(tsum)

        if min_val > tsum:
            min_val = tsum
            ans_xys = [[a, b]]
        elif min_val == tsum:
            ans_xys.append([a, b])

ans_xys.sort(key=lambda x:(x[0], x[1]))
print(*ans_xys[0], min_val)