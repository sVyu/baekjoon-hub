import sys
input = sys.stdin.readline
from collections import deque

def solve():
    N, INF, cnt = -1, int(2e5), 0
    inc_xy = [[0, 1], [1, 0], [0, -1], [-1, 0]]

    while (N != 0):
        N = int(input())
        if N == 0:
            break
        cnt += 1

        board = [list(map(int, input().split())) for _ in range(N)]
        rupee = [[INF]*N for _ in range(N)]
        # print(rupee)
        rupee[0][0] = board[0][0]

        q = deque([[0, 0]])
        while q:
            x, y = q.popleft()
            for px, py in inc_xy:
                nx, ny = x+px, y+py
                if 0 <= nx < N and 0 <= ny < N:
                    if rupee[nx][ny] > rupee[x][y] + board[nx][ny]:
                        rupee[nx][ny] = rupee[x][y] + board[nx][ny]
                        q.append([nx, ny])

        print(f'Problem {cnt}: {rupee[N-1][N-1]}')

solve()