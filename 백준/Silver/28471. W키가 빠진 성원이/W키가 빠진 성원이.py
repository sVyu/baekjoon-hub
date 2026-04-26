import sys
input = sys.stdin.readline
from collections import deque

N = int(input())
board = [list(input().rstrip()) for _ in range(N)]
# print(board)
inc_xy = [[0, 1], [1, 1], [1, -1], [0, -1], [-1, -1], [-1, 0], [-1, 1]]
visited = [[False]*N for _ in range(N)]

q = deque([[x, y] for x in range(N) for y in range(N) if board[x][y]=='F'])
x, y = q[0]
visited[x][y] = True

ans = 0
while q:
    x, y = q.popleft()
    for px, py in inc_xy:
        nx, ny = x+px, y+py
        if 0 <= nx < N and 0 <= ny < N:
            if board[nx][ny] == '.' and not visited[nx][ny]:
                visited[nx][ny] = True
                q.append([nx, ny])
                ans += 1

print(ans)