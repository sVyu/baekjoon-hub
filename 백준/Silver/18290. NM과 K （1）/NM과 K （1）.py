import sys
input = sys.stdin.readline

def btr(board, visited, val, max_ans, cnt, K, x, y, N, M, inc_xy):
    val += board[x][y]

    if cnt == K:
        max_ans[0] = max(max_ans[0], val)
    else:
        visited[x][y] = True
        for nx in range(x, N):
            for ny in range(0 if nx != x else y, M):
                if not visited[nx][ny]:
                    pos = True
                    for px, py in inc_xy:
                        kx, ky = nx + px, ny + py
                        if 0 <= kx < N and 0 <= ky < M and visited[kx][ky]:
                            # print(x, y, "//", nx, ny, kx, ky)
                            pos = False
                            break

                    if pos:
                        btr(board, visited, val, max_ans, cnt+1, K, nx, ny, N, M, inc_xy)

        visited[x][y] = False

def solve():
    N, M, K = map(int, input().split())

    board = [list(map(int, input().split())) for _ in range(N)]
    visited = [[False]*M for _ in range(N)]
    max_ans = [-int(1e6)]
    inc_xy = [[1, 0], [0, 1], [-1, 0], [0, -1]]

    for x in range(N):
        for y in range(M):
            btr(board, visited, 0, max_ans, 1, K, x, y, N, M, inc_xy)

    print(max_ans[0])

solve()