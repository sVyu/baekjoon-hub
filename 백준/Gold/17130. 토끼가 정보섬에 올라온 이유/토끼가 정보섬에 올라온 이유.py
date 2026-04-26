import sys
input = sys.stdin.readline
from collections import deque

def solve():
    N, M = map(int, input().split())
    board = [list(input().rstrip()) for _ in range(N)]
    dp = [[0]*M for _ in range(N)]
    ans = -1
    inc_x = [-1, 0, 1]
    xy_set = set()

    q = deque()
    for x in range(N):
        for y in range(M):
            if board[x][y] == 'R':
                q.append([x, y])

    if q[0][1] == M-1:
        print(-1)
        return

    while q:
        x, y = q.popleft()
        # print(x, y)
        if board[x][y] == 'C':
            dp[x][y] += 1

        for px in inc_x:
            nx = x+px
            if not (0 <= nx < N):
                continue
            elif board[nx][y+1] == '#':
                continue
            elif board[nx][y+1] == 'O':
                ans = max(ans, dp[x][y])

            # 'O' / 'C' / '.'
            if y < M-2:
                dp[nx][y+1] = max(dp[x][y], dp[nx][y+1])
                if tuple([nx, y+1]) not in xy_set:
                    xy_set.add(tuple([nx, y+1]))
                    q.append([nx, y+1])

    print(ans)

solve()