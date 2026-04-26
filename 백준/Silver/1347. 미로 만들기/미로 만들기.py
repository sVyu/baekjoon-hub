import sys
input = sys.stdin.readline

def solve():
    N = int(input())
    ds = list(input().rstrip())
    pxy = [[1, 0], [0, -1], [-1, 0], [0, 1]]
    max_x, max_y, min_x, min_y = 0, 0, 0, 0
    nx, ny = 0, 0
    now_p = 0

    for d in ds:
        if d == 'L':
            now_p = (now_p-1) % 4
        elif d == 'R':
            now_p = (now_p+1) % 4
        else: # F:
            px, py = pxy[now_p]
            if px != 0:
                nx += px
                max_x = max(max_x, nx)
                min_x = min(min_x, nx)
            else:
                ny += py
                max_y = max(max_y, ny)
                min_y = min(min_y, ny)
    # print(max_x, max_y, min_x, min_y)

    tx, ty = max_x-min_x+1, max_y-min_y+1
    nx, ny = -min_x, -min_y
    board = [['#']*ty for _ in range(tx)]
    board[nx][ny] = '.'
    now_p = 0

    for d in ds:
        if d == 'L':
            now_p = (now_p-1) % 4
        elif d == 'R':
            now_p = (now_p+1) % 4
        else:
            px, py = pxy[now_p]
            nx += px
            ny += py
            board[nx][ny] = '.'

    for x in range(tx):
        print(*board[x], sep='')

solve()