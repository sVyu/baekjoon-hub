import sys
input = sys.stdin.readline
from collections import deque

inc_xy = [[x, y] for x in [-1, 0, 1] for y in [-1, 0, 1] if x|y]
# print(inc_xy)
m, n, s = map(int, input().split())
while not (not m and not n and not s):
    board = [[0]*n for _ in range(m)]
    visited = [[0]*n for _ in range(m)]

    q = deque()
    for _ in range(s):
        x, y = map(int, input().split())
        x -= 1; y-= 1
        q.append([x, y])
        visited[x][y] = True

    cnt = 0
    while q:
        cnt += 1
        for _ in range(len(q)):
            x, y = q.popleft()
            for px, py in inc_xy:
                nx, ny = x+px, y+py
                if 0 <= nx < m and 0 <= ny < n:
                    if not visited[nx][ny]:
                        visited[nx][ny] = True
                        q.append([nx, ny])
    print(cnt)
    input()
    m, n, s = map(int, input().split())