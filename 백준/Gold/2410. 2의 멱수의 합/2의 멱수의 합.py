N = int(input())
dp = [1]+[0]*N
mod = int(1e9)

for i in range(1, N+1):
    if i % 2 == 1:
        dp[i] = dp[i-1]
    else:
        dp[i] = dp[i-1]+dp[i//2]
        dp[i] %= mod

print(dp[N])