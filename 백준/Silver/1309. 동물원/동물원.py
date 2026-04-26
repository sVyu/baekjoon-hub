N = int(input())
dp = [0, 3, 7] + [0]*(N-2)
for n in range(3, N+1):
    dp[n] = (2*dp[n-1] + dp[n-2]) % 9901
print(dp[N])