def solve():
    N = int(input())
    ns = [0] + list(map(int, input().split()))
    M = int(input())
    ms = list(map(int, input().split()))
    # print(ms)
    w = 30001

    dp = [[0]*w for _ in range(N+1)]
    for i in range(1, N+1):
        # \\\\\\
        for y in range(w-ns[i]):
            dp[i][y+ns[i]] += dp[i-1][y]

        # //////
        for y in range(ns[i], w):
            dp[i][y-ns[i]] += dp[i-1][y]

        # ││││││
        for y in range(w):
            dp[i][y] += dp[i-1][y]

        dp[i][ns[i]+15000] += 1
        dp[i][-ns[i]+15000] += 1
    # print(dp[N][15000:15030])

    for m in ms:
        print("Y", end=' ') if (m <= 15000) and (dp[N][m+15000] > 0) else print("N", end=' ')

solve()