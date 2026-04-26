import sys
input = sys.stdin.readline
from collections import deque

N, K = map(int, input().split())
board = [list(map(int, input().split())) for _ in range(N)]
q = deque()
inc_xy = [[0, 1], [1, 0], [0, -1], [-1, 0]]

vs = [[] for _ in range(K+1)]
for x in range(N):
    for y in range(N):
        if board[x][y] != 0:
            vs[board[x][y]].append([x, y])

for k in range(1, K+1):
    for x, y in vs[k]:
        q.append([x, y, k])
# print(q)

S, X, Y = map(int, input().split())
for _ in range(S):
    for _ in range(len(q)): #
        x, y, k = q.popleft()
        # print(x, y, k)
        for px, py in inc_xy:
            nx, ny = x+px, y+py
            if 0 <= nx < N and 0 <= ny < N and board[nx][ny] == 0:
                board[nx][ny] = k
                q.append([nx, ny, k])

# for x in range(N):
#     print(board[x])

print(board[X-1][Y-1])