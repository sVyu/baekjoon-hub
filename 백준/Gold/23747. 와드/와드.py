import sys
input = sys.stdin.readline
from collections import deque

R, C = map(int, input().split())
board = [list(input().rstrip()) for _ in range(R)]

x, y = map(int, input().split())
x -= 1; y -= 1
cmds = list(input().rstrip())
ans = [['#']*C for _ in range(R)]

inc_xy = [[0, 1], [1, 0], [0, -1], [-1, 0]]
UDLR = dict({'U': [-1, 0], 'D': [1, 0], 'L': [0, -1], 'R': [0, 1]})

for c in cmds:
    if c == 'W':
        ans[x][y] = '.'
        now = board[x][y]
        q = deque([[x, y]])
        while q:
            tx, ty = q.popleft()
            for px, py in inc_xy:
                nx, ny = tx+px, ty+py
                if (0 <= nx < R) and (0 <= ny < C) and (board[nx][ny] == now) and (ans[nx][ny] != '.'):
                    ans[nx][ny] = '.'
                    q.append([nx, ny])
        continue

    px, py = UDLR[c]
    nx, ny = x+px, y+py
    if 0 <= nx < R and 0 <= ny < C:
        x, y = nx, ny

ans[x][y] = '.'
for px, py in inc_xy:
    nx, ny = x+px, y+py
    if 0 <= nx < R and 0 <= ny < C:
        ans[nx][ny] = '.'

for x in range(R):
    print(*ans[x], sep='')