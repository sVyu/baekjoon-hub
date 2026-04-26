import sys
input = sys.stdin.readline

def dfs(board, visited, inc_xy, x, y, cnt, group):
    visited[x][y] = True
    # print(x, y, cnt)

    nx, ny = x + inc_xy[board[x][y]][0], y + inc_xy[board[x][y]][1]
    if not visited[nx][ny]:
        group[x][y] = dfs(board, visited, inc_xy, nx, ny, cnt, group)
    else:
        group[x][y] = cnt if group[nx][ny] == 0 else group[nx][ny]

    return group[x][y]

def solve():
    N, M = map(int, input().split())
    board = [list(input().rstrip()) for _ in range(N)]

    visited = [[False]*M for _ in range(N)]
    inc_xy = dict({'U':[-1, 0], 'D':[1, 0], 'L' : [0, -1], 'R' : [0, 1]})
    group = [[0]*M for _ in range(N)]

    cnt = 1
    for x in range(N):
        for y in range(M):
            if not visited[x][y]:
                # cnt = dfs(board, visited, inc_xy, x, y, cnt, group)+1
                cnt = max(cnt, dfs(board, visited, inc_xy, x, y, cnt, group)+1)

    # for x in range(N):
    #     print(group[x])
    print(cnt-1)

solve()