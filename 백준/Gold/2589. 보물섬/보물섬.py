import sys
input = sys.stdin.readline
from collections import deque

h, w = map(int, input().split())
board = [list(input().rstrip()) for _ in range(h)]
inc_xy = [[1, 0], [0, 1], [-1, 0], [0, -1]]
ans = 0

for x in range(h):
    for y in range(w):
        if board[x][y] == 'L':
            visited = [[False]*w for _ in range(h)]
            visited[x][y] = True

            q = deque([[x, y, 0]])
            while q:
                kx, ky, cnt = q.popleft()
                # print(kx, ky)
                ans = max(ans, cnt)
                for px, py in inc_xy:
                    nx, ny = kx+px, ky+py
                    if 0 <= nx < h and 0 <= ny < w and board[nx][ny] == 'L' and not visited[nx][ny]:
                        visited[nx][ny] = True
                        q.append([nx, ny, cnt+1])

print(ans)