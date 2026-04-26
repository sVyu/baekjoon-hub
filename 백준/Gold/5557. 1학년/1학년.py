N = int(input())
ns = list(map(int, input().split()))

dp = [[0]*21 for _ in range(N-1)]
dp[0][ns[0]] = 1
# print(dp)

for i in range(1, N-1):
    for k in range(21-ns[i]):
        dp[i][k+ns[i]] += dp[i-1][k]
    for k in range(ns[i], 21):
        dp[i][k-ns[i]] += dp[i-1][k]

# for x in range(N-1):
#     print(dp[x])

print(dp[N-2][ns[N-1]])