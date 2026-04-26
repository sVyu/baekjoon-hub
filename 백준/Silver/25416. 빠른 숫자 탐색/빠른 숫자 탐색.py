from collections import deque

def solve():
    board = [list(map(int, input().split())) for _ in range(5)]
    x, y = map(int, input().split())
    if board[x][y] == 1:
        print(0)
        return

    visited = [[False]*5 for _ in range(5)]
    visited[x][y] = True

    inc_xy = [[1, 0], [0, 1], [-1, 0], [0, -1]]

    q = deque([[x, y, 0]])
    while q:
        x, y, cnt = q.popleft()
        for px, py in inc_xy:
            nx, ny = x+px, y+py
            if 0 <= nx < 5 and 0 <= ny < 5 and board[nx][ny] != -1 and not visited[nx][ny]:
                if board[nx][ny] == 1:
                    print(cnt+1)
                    return
                visited[nx][ny] = True
                q.append([nx, ny, cnt+1])
    print(-1)

solve()