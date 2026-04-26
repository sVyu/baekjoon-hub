from collections import deque

M, N = map(int, input().split())
board = [list(map(int, input())) for _ in range(N)]
cnt = [[N*M]*M for _ in range(N)]
inc_xy = [[0, 1], [1, 0], [0, -1], [-1, 0]]

q = deque([[0, 0, 0]]) # x, y, 부순 횟수
while q:
    x, y, c = q.popleft()
    if cnt[x][y] > c:
        cnt[x][y] = c
        for px, py in inc_xy:
            nx, ny = x+px, y+py
            if 0 <= nx < N and 0 <= ny < M:
                q.append([nx, ny, c+board[nx][ny]])

print(cnt[N-1][M-1])