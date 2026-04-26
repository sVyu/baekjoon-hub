N, K = map(int, input().split())

ss = list(map(int, input().split()))
hs = list(map(int, input().split()))

dp = [[0]*101 for _ in range(N+1)]
for i in range(1, N+1):
    # !!
    for y in range(101):
        dp[i][y] = dp[i-1][y]

    for y in range(101-hs[i-1]):
        dp[i][y] = max(dp[i][y], dp[i-1][y+hs[i-1]] + ss[i-1])

    tmp_dp = [0]*101
    for y in range(101):
        if y+K <= 100:
            tmp_dp[y+K] = dp[i][y]
        else:
            tmp_dp[100] = max(tmp_dp[100], dp[i][y])

    dp[i] = tmp_dp

print(max(dp[N]))