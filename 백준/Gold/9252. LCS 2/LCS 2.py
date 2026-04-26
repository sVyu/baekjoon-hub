import sys
sys.setrecursionlimit(10**4)

def recursion(dp, x, y, str2):
    if dp[x][y] != 0:
        if dp[x][y] == dp[x-1][y-1]:
            recursion(dp, x-1, y-1, str2)
        elif dp[x][y] == dp[x-1][y]:
            recursion(dp, x-1, y, str2)
        elif dp[x][y] == dp[x][y-1]:
            recursion(dp, x, y-1, str2)
        else:
            recursion(dp, x-1, y-1, str2)
            # +1 보정되어있으므로 y-1
            print(str2[y-1], end='')

def solve():
    str1, str2 = list(input()), list(input())
    h, w = len(str1), len(str2)
    dp = [[0] * (w+1) for _ in range(h+1)]

    for i in range(1, h+1):
        for j in range(1, w+1):
            if str1[i-1] == str2[j-1]:
                dp[i][j] = dp[i-1][j-1] + 1
            else:
                dp[i][j] = max(dp[i][j-1], dp[i-1][j])
        # print(dp[i])

    print(dp[h][w])
    recursion(dp, h, w, str2)

solve()