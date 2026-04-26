from collections import deque

N, M = map(int, input().split())
board = [list(map(int, input().split())) for _ in range(N)]
visited = [[False]*M for _ in range(N)]
inc_xy = [[x, y] for x in [-1, 0, 1] for y in [-1, 0, 1] if x|y]
# print(inc_xy)

hs = [[] for _ in range(501)]
for x in range(N):
    for y in range(M):
        hs[board[x][y]].append([x, y])

# for x in range(10):
#     print(x, hs[x])

d = deque()
ans = 0
for h in range(500, -1, -1):
    for hx, hy in hs[h]:
        if visited[hx][hy]:
            continue

        d = deque([[hx, hy]])
        peaks = [[hx, hy]]

        # 같은 높이 집합
        while d:
            x, y = d.popleft()
            visited[x][y] = True
            for px, py in inc_xy:
                nx, ny = x+px, y+py
                if 0 <= nx < N and 0 <= ny < M and\
                    board[nx][ny] == h and not visited[nx][ny]:
                    visited[nx][ny] = True
                    d.append([nx, ny])
                    peaks.append([nx, ny])

        # 산봉우리인가
        is_peak = True
        for x, y in peaks:
            for px, py in inc_xy:
                nx, ny = x+px, y+py
                if 0 <= nx < N and 0 <= ny < M and board[nx][ny] > h:
                    is_peak = False
                    break

            if not is_peak:
                break

        if is_peak:
            ans += 1

print(ans)