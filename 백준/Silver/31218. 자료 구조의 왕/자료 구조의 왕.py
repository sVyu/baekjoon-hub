import sys
input = sys.stdin.readline

n, m, Q = map(int, input().split())
board = [[0]*m for _ in range(n)]
rest = n*m

for _ in range(Q):
    cmd = list(map(int, input().split()))
    if cmd[0] == 1:
        _, dy, dx, y, x = cmd
        y, x = y-1, x-1
        while not board[y][x]:
            board[y][x] = 1
            rest -= 1
            ny, nx = y+dy, x+dx
            if 0 <= ny < n and 0 <= nx < m:
                y, x = ny, nx
            else:
                break
    elif cmd[0] == 2:
        _, y, x = cmd
        print(board[y-1][x-1])
    else: # cmd[0] == 3:
        print(rest)