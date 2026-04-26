def solve():
    N = int(input())
    if N <= 6:
        print(N)
        return

    dp = [i for i in range(N+1)]

    for i in range(4, N+1):
        buffer = dp[i-3]
        base = buffer*2
        dp[i] = max(dp[i], base)

        for j in range(i+1, N+1):
            dp[j] = max(dp[j], base+(j-i)*buffer)

    print(dp[N])

solve()