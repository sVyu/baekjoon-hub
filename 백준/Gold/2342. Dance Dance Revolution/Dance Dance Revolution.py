def cal_energy(std, k):
    if std == 0:
        return 2
    elif std == k:
        return 1
    # std : 1~4
    elif abs(std-k) != 2:
        return 3
    else:
        return 4

ns = list(map(int, input().split()))
# print(ns)

INF = 4*(int(1e5))+1
pre_dp = [[INF]*5 for _ in range(5)]
pre_dp[0][0] = 0

for n in ns[:-1]:
    # n : 1 ~ 4
    now_dp = [[INF]*5 for _ in range(5)]
    for x in range(5):
        for y in range(5):
            if pre_dp[x][y] != INF:
                now_dp[n][y] = min(now_dp[n][y], pre_dp[x][y]+cal_energy(x, n))
                now_dp[x][n] = min(now_dp[x][n], pre_dp[x][y]+cal_energy(y, n))

    # for x in range(5):
    #     print(now_dp[x])
    # print()

    pre_dp = now_dp

ans = min(min(pre_dp[x]) for x in range(5))
print(ans if ans != INF else 0)