def count(alphas: list):
    cnt, max_cnt = 1, 1
    pre_a = '_'
    for a in alphas:
        if pre_a == a:
            cnt += 1
            max_cnt = max(cnt, max_cnt)
        else:
            pre_a = a
            cnt = 1
    return max_cnt

def solve():
    N = int(input())
    board = [list(input()) for _ in range(N)]

    ans = 0
    for x in range(N):
        for y in range(N):
            if y < N-1:
                board[x][y], board[x][y+1] = board[x][y+1], board[x][y]
                ans = max(ans, count([board[i][y] for i in range(N)]))
                ans = max(ans, count([board[i][y+1] for i in range(N)]))
                ans = max(ans, count([board[x][i] for i in range(N)]))
                board[x][y], board[x][y+1] = board[x][y+1], board[x][y]

            if x < N-1:
                board[x][y], board[x+1][y] = board[x+1][y], board[x][y]
                ans = max(ans, count([board[x][i] for i in range(N)]))
                ans = max(ans, count([board[x+1][i] for i in range(N)]))
                ans = max(ans, count([board[i][y] for i in range(N)]))
                board[x][y], board[x+1][y] = board[x+1][y], board[x][y]

    print(ans)

solve()