import sys
input = sys.stdin.readline

def recursion(N, board, x, y, d):
    next_d = (d//3)
    for nx in range(x + next_d, x + next_d*2):
        for ny in range(y + next_d, y + next_d*2):
            board[nx][ny] = ' '

    if d > 1: # d >= 3
        for nx in range(x, x+d, next_d):
            for ny in range(y, y+d, next_d):
                # 중앙 부분 처리했으니 continue
                if (nx == x+next_d) and (ny == y+next_d):
                    continue
                recursion(N, board, nx, ny, next_d)

def solve():
    N = int(input())
    board = [['*']*N for _ in range(N)]

    recursion(N, board, 0, 0, N)
    for x in range(N):
        print(*board[x], sep='')

solve()