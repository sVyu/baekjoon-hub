import sys
input = sys.stdin.readline
from collections import deque

N, M = map(int, input().split())
board = [list(input().rstrip()) for _ in range(N)]
visited = [[False]*M for _ in range(N)]
inc_xy = [[0,1], [1,0], [0,-1], [-1,0]]

# for x in range(N):
#     print(board[x])

q = deque()
for x in range(N):
    for y in range(M):
        if board[x][y] == 'I':
            q.append([x, y])
            visited[x][y] = True

ans = 0
while q:
    x, y = q.popleft()
    for px, py in inc_xy:
        nx, ny = x+px, y+py
        if 0 <= nx < N and 0 <= ny < M and (board[nx][ny] != 'X') and not visited[nx][ny]:
            visited[nx][ny] = True
            q.append([nx, ny])
            if board[nx][ny] == 'P':
                ans += 1

print(ans if ans != 0 else 'TT')