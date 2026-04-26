N, K = map(int, input().split())
INF = int(1e9)

dp = [[0]*(N+1) for _ in range(K+1)]
for y in range(N+1):
    dp[1][y] = 1

for x in range(2, K+1):
    for y in range(N+1):
        for k in range(y+1):
            dp[x][y] = (dp[x][y] + (dp[x-1][k])) % INF

# for x in range(K+1):
#     print(dp[x])

print(dp[K][N])