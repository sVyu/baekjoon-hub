# 참고 : https://studyandwrite.tistory.com/387
import sys
input = sys.stdin.readline
sys.setrecursionlimit(int(1e6))

def dfs(N, M, board, dp, x, y, inc_xy):
    # print(x, y)
    if x == N-1 and y == M-1:
        return 1

    if dp[x][y] != -1:
        return dp[x][y]

    cnt = 0
    for px, py in inc_xy:
        nx, ny = x + px, y + py
        if 0 <= nx < N and 0 <= ny < M and board[x][y] > board[nx][ny]:
            cnt += dfs(N, M, board, dp, nx, ny, inc_xy)

    dp[x][y] = cnt
    return cnt

def solve():
    N, M = map(int, input().split())
    board = [list(map(int, input().split())) for _ in range(N)]
    inc_xy = [[1, 0], [0, 1], [-1, 0], [0, -1]]

    dp = [[-1]*M for _ in range(N)]
    print(dfs(N, M, board, dp, 0, 0, inc_xy))

solve()