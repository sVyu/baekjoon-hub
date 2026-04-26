import sys
input = sys.stdin.readline
sys.setrecursionlimit(int(1e5))
from collections import defaultdict

def dfs(board, w, h, x, y, inc_xy):
    if board[x][y] == 1:
        board[x][y] = 0
        for p_x, p_y in inc_xy:
            nx, ny = x + p_x, y + p_y
            if 0 <= nx < h and 0 <= ny < w:
                dfs(board, w, h, nx, ny, inc_xy)

        return 1

    else:
        return 0


def solve():
    while True:
        w, h = map(int, input().split())
        if w == 0:
            return 0

        board = [list(map(int, input().split())) for _ in range(h)]
        inc_xy = [[0, 1], [1, 1], [1, 0], [1, -1], [0, -1], [-1, -1], [-1, 0], [-1, 1]]

        ans = 0
        for x in range(h):
            for y in range(w):
                ans += dfs(board, w, h, x, y, inc_xy)
        print(ans)

solve()