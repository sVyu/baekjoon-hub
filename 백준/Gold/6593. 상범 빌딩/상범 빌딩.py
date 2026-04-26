import sys
input = sys.stdin.readline
from collections import deque

L, R, C = map(int, input().split())
inc_xyz = [[0, 0, 1], [0, 1, 0], [0, 0, -1], [0, -1, 0], [1, 0, 0], [-1, 0, 0]]
while not (L == 0 and R == 0 and C == 0):
    visited = [[[False]*C for _ in range(R)] for _ in range(L)]
    board = []
    for _ in range(L):
        board.append([list(input().rstrip()) for _ in range(R)])
        input()
    # print(board)

    q = deque()
    for z in range(L):
        for x in range(R):
            for y in range(C):
                if board[z][x][y] == 'S':
                    q.append([z, x, y, 0])
                    visited[z][x][y] = True
    # print(szxy)

    can_sb_escape = False
    while q:
        z, x, y, cnt = q.popleft()
        # print(z, x, y, cnt)
        for pz, px, py in inc_xyz:
            nz, nx, ny = z+pz, x+px, y+py
            if 0 <= nz < L and 0 <= nx < R and 0 <= ny < C:
                if board[nz][nx][ny] != '#' and not visited[nz][nx][ny]:
                    if board[nz][nx][ny] == 'E':
                        can_sb_escape = True
                        print(f'Escaped in {cnt+1} minute(s).')
                        q = []
                        break
                    q.append([nz, nx, ny, cnt+1])
                    visited[nz][nx][ny] = True

    if not can_sb_escape:
        print('Trapped!')

    L, R, C = map(int, input().split())