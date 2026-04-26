import sys
input = sys.stdin.readline
from collections import deque

def solve():
    n, m = map(int, input().split())
    board = [list(map(int, input().split())) for _ in range(n)]
    visited = [[False]*m for _ in range(n)]
    ans = [[0]*m for _ in range(n)]
    inc_xy = [[0, 1], [1, 0], [0, -1], [-1, 0]]

    q = deque()
    for x in range(n):
        for y in range(m):
            if board[x][y] == 2:
                q.append([x, y, 1])
                visited[x][y] = True

    while q:
        x, y, cnt = q.popleft()
        for px, py in inc_xy:
            nx, ny = x+px, y+py
            if 0 <= nx < n and 0 <= ny < m and board[nx][ny] == 1 and not visited[nx][ny]:
                visited[nx][ny] = True
                ans[nx][ny] = cnt
                q.append([nx, ny, cnt+1])

    for x in range(n):
        # print(*ans[x])
        for y in range(m):
            if visited[x][y]:
                print(ans[x][y], end=' ')
            else:
                print(0 if board[x][y] == 0 else -1, end=' ')
        print()

solve()