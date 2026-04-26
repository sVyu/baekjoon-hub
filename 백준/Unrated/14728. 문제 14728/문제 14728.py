N, T = map(int, input().split())
dp = [[0]*(T+1) for _ in range(N+1)]

for x in range(1, N+1):
    K, S = map(int, input().split())
    for y in range(1, T+1):
        dp[x][y] = dp[x-1][y]
        dp[x][y] = max(dp[x][y], dp[x][y-1])
        if y >= K:
            dp[x][y] = max(dp[x][y], dp[x-1][y-K]+S)

print(dp[N][T])