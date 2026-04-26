import sys
input = sys.stdin.readline

def dfs(R, C, K, board, x, y, inc_xy, ans, cnt):
    board[x][y] = '_'
    # print("[1]", x, y, ans)
    for px, py in inc_xy:
        nx, ny = x + px, y + py
        if (0 <= nx < R) and (0 <= ny < C) and (board[nx][ny] == '.') and (cnt < K):
            if [nx, ny, cnt+1] == [0, C-1, K]:
                board[x][y] = '.'
                return ans + 1

            else:
                ans = dfs(R, C, K, board, nx, ny, inc_xy, ans, cnt+1)
                # print("[2]", x, y, ans)

    board[x][y] = '.'
    return ans

def solve():
    R, C, K = map(int, input().split())
    if (R+C-1 > K):
        print(0);
        return

    board = [list(input().rstrip()) for _ in range(R)]
    inc_xy = [[0, 1], [1, 0], [0, -1], [-1, 0]]

    print(dfs(R, C, K, board, R-1, 0, inc_xy, 0, 1))

solve()