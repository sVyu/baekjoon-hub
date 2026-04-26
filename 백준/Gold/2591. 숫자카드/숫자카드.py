def solve():
    ns = [0] + list(map(int, input()))
    N = len(ns)
    dp = [[0, 0] for _ in range(N)] 
    # print(ns)

    dp[1][0] = 1
    for i in range(2, N):
        if ns[i] == 0:
            if not (1 <= ns[i-1] <= 3) :
                print(0)
                return
        dp[i][1] = dp[i-1][0] if (ns[i-1]*10+ns[i]) <= 34 else 0
        dp[i][0] = sum(dp[i-1]) if ns[i] != 0 else 0

    print(sum(dp[N-1]))

solve()