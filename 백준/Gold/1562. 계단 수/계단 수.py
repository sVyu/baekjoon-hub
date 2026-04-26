def solve():
    block = 1 << 10
    blocks = block*10

    N = int(input())
    dp = [[0]*blocks for _ in range(N+1)]
    mod = int(1e9)

    for i in range(1, 10):
        dp[1][(block*i) + (1 << i)] = 1

    for i in range(1, N):
        for j in range(blocks):
            n = j // block

            for k in range(10):
                t = (1 << k)
                next_j = j | t

                if n == (k-1):
                    next_j += block
                    dp[i+1][next_j] = (dp[i+1][next_j] + dp[i][j]) % mod
                if n == (k+1):
                    next_j -= block
                    dp[i+1][next_j] = (dp[i+1][next_j] + dp[i][j]) % mod

    print(sum([dp[N][block*i + (block-1)] for i in range(10)]) % mod)

solve()