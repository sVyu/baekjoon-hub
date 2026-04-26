N = int(input())
mod = int(1e4)+7

dp = [[0]*10 for _ in range(N)]
dp[0] = [1]*10
# print(dp)

for x in range(1, N):
    for y in range(10):
        for k in range(y+1):
            dp[x][y] = (dp[x][y] + dp[x-1][k]) % mod
# print(dp)

print(sum(dp[N-1]) % mod)