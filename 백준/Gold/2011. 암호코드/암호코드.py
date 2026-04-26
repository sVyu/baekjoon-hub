def solve():
    ns = list(map(int, input()))
    len_ns = len(ns)
    dp = [[0, 0] for _ in range(len_ns)]
    mod = int(1e6)

    pos = True
    for i in range(len_ns):
        if ns[i] == 0:
            if i > 0:
                if ns[i-1] == 0:
                    pos = False
                elif ns[i-1] in [1, 2]:
                    dp[i][1] = dp[i-1][0]
            else:
                pos = False
        else:
            if i > 0:
                dp[i][0] = sum(dp[i-1]) % mod
                if (ns[i-1] == 1) or (ns[i-1] == 2 and ns[i] <= 6):
                    dp[i][1] = dp[i-1][0]
            else:
                dp[i][0] = 1

        if not pos:
            print(0)
            return

    # print(dp)
    print(sum(dp[len_ns-1]) % mod)

solve()