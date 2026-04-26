N, M = map(int, input().split())
board = [list(map(int, input().split())) for _ in range(N)]
ds = [[0, 1], [1, 0], [0, -1], [-1, 0]]
ans = []

def check_loop(x, board):
    backuped_x = x
    y, d = 0, 0
    visited = [[set() for _ in range(M)] for _ in range(N)]
    # visited[x][y].add(d)

    while d not in visited[x][y]:
        visited[x][y].add(d)
        px, py = ds[d]
        nx, ny = x+(px*board[x][y]), y+(py*board[x][y])

        if 0 <= nx < N and 0 <= ny < M:
            d = (d+1) % 4
            x, y = nx, ny
        else:
            return

    ans.append(backuped_x)

def solve():
    for x in range(N):
        check_loop(x, board)
    print(len(ans))
    print(*[n+1 for n in ans], end='')

solve()