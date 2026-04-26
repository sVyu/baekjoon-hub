import sys
input = sys.stdin.readline

def solve():
    N, M = map(int, input().split())
    ms, cs = list(map(int, input().split())), list(map(int, input().split()))
    w = sum(cs)

    dp = [[0]*(w+1) for _ in range(N+1)]
    for x in range(1, N+1):
        m, c = ms[x-1], cs[x-1]
        for y in range(c):
            dp[x][y] = dp[x-1][y]
        for y in range(c, w+1):
            dp[x][y] = max(dp[x-1][y], m+dp[x-1][y-c])

    # for x in range(1, N+1):
    #     print(dp[x])

    ans = -1
    for y in range(w+1):
        if dp[N][y] >= M:
            ans = y
            break
    print(ans)

solve()