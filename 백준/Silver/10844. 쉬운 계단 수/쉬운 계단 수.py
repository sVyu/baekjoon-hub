N = int(input())
dp = [[0]*10 for _ in range(N)]

for y in range(1, 10):
    dp[0][y] = 1

for x in range(1, N):
    for y in range(10):
        if y >= 1:
            dp[x][y] += dp[x-1][y-1]
        if y <= 8:
            dp[x][y] += dp[x-1][y+1]

# for x in range(N):
#     print(dp[x], sum(dp[x]))
print(sum(dp[N-1]) % int(1e9))