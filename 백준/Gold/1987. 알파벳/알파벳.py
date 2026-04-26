R, C = map(int, input().split())
board = [input() for _ in range(R)]
inc_xy = [[0, 1], [1, 0], [0, -1], [-1, 0]]
visited = [[False]*C for _ in range(R)]
alphas = [False]*26
alphas[ord(board[0][0])-65] = True

global ans
ans = 1

def btr(x, y, cnt):
    global ans
    ans = max(ans, cnt)
    if ans >= 26:
        return

    for px, py in inc_xy:
        nx, ny = x+px, y+py
        if 0 <= nx < R and 0 <= ny < C:
            oa = ord(board[nx][ny])-65
            if not visited[nx][ny] and not alphas[oa]:
                visited[nx][ny] = True
                alphas[oa] = True
                btr(nx, ny, cnt+1)

                visited[nx][ny] = False
                alphas[oa] = False

def solve():
    visited[0][0] = True
    btr(0, 0, 1)
    print(ans)

solve()