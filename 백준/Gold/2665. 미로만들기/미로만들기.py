import sys
input = sys.stdin.readline
from collections import deque

def solve():
    n = int(input())
    board = [list(map(int, input().rstrip())) for _ in range(n)]
    board = [[0 if board[x][y] == 1 else 1 for y in range(n)] for x in range(n)]
    # print(board)
    inc_xy = [[0, 1], [1, 0], [0, -1], [-1, 0]]

    INF = 2501
    cnts = [[INF]*n for _ in range(n)]
    # cnt[0][0] = 0

    que = deque([[0, 0, 0]])
    while que:
        x, y, cnt = que.popleft()
        if cnts[x][y] > cnt:
            cnts[x][y] = cnt
            for px, py in inc_xy:
                nx, ny = x+px, y+py
                if 0 <= nx < n and 0 <= ny < n:
                    next_cnt = cnt + board[nx][ny]
                    if cnts[nx][ny] > next_cnt:
                        que.append([nx, ny, next_cnt])
                        # print(que)

    # for x in range(n):
    #     print(cnts[x])

    print(cnts[n-1][n-1])

solve()