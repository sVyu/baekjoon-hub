import sys
input = sys.stdin.readline
from collections import deque

def board_clear(N, board):
    for x in range(N):
        if sum(board[x]) != 0:
            return False
    return True

def solve():
    N, M = map(int, input().split())
    board = [list(map(int, input().split())) for _ in range(N)]
    inc_xy = [[1, 0], [0, 1], [-1, 0], [0, -1]]

    hr = 0
    while not board_clear(N, board):
        cnt = [[0]*M for _ in range(N)]
        visited = [[False]*M for _ in range(N)]
        visited[0][0] = True
        q = deque([[0, 0]])

        while q:
            x, y = q.popleft()
            for px, py in inc_xy:
                nx, ny = x + px, y + py
                if 0 <= nx < N and 0 <= ny < M:
                    if board[nx][ny] != 0:
                        cnt[nx][ny] += 1

                    # board[nx][ny] == 0
                    elif not visited[nx][ny]:
                        visited[nx][ny] = True
                        q.append([nx, ny])

        for x in range(N):
            for y in range(M):
                if cnt[x][y] >= 2:
                    board[x][y] = 0

        hr += 1
        # print(hr)

    print(hr)

solve()