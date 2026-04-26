def solve():
    N = int(input())
    ns = list(map(int, input().split()))
    ans = ns[0]

    dp = [[ns[0], -1], [0, -1]]
    for i in range(1, N):
        dp[0][1] = max(ns[i], dp[0][0]+ns[i])
        dp[1][1] = max(dp[0][0], dp[1][0]+ns[i])
        ans = max(ans, dp[0][1], dp[1][1])

        dp[0][0] = dp[0][1]
        dp[1][0] = dp[1][1]

    print(ans)

solve()