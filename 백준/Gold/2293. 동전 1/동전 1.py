def solve():
    n, k = map(int, input().split())
    dp = [0]*(k+1)
    dp[0] = 1

    for _ in range(n):
        num = int(input())
        for i in range(num, k+1):
            dp[i] = dp[i-num] + dp[i]

    print(dp[k])

solve()