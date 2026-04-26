import sys
input = sys.stdin.readline
sys.setrecursionlimit(int(1e6))

def dfs(N, board, dp, inc_xy, x, y):
    if dp[x][y] != -1:
        return dp[x][y]

    next_cnt = 0
    for px, py in inc_xy:
        nx, ny = x+px, y+py
        if 0 <= nx < N and 0 <= ny < N and board[x][y] < board[nx][ny]:
            next_cnt = max(next_cnt, dfs(N, board, dp, inc_xy, nx, ny))

    dp[x][y] = next_cnt+1
    return dp[x][y]

def solve():
    N = int(input())
    board = [list(map(int, input().split())) for _ in range(N)]
    dp = [[-1]*N for _ in range(N)]
    inc_xy = [[1, 0], [0, 1], [-1, 0], [0, -1]]

    for x in range(N):
        for y in range(N):
            dfs(N, board, dp, inc_xy, x, y)

    # for x in range(N):
    #     print(dp[x])

    print(max([max(dp[x]) for x in range(N)]))

solve()