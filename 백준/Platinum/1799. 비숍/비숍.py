def btr(board:list, checks:list, N, len_board, std_x):
    global cnt, max_cnt

    for i in range(std_x, len_board):
        for j in range(len(board[i])):
            x, y = board[i][j]
            if not checks[N-x+y]:
                checks[N-x+y] = True
                cnt += 1
                max_cnt = max(max_cnt, cnt)

                btr(board, checks, N, len_board, i+1)
                checks[N-x+y] = False
                cnt -= 1

def solve():
    N = int(input())
    input_board = [list(map(int, input().split())) for _ in range(N)]

    # separated boards : 흑백 따로
    sep_boards = [[[] for _ in range(N)], [[] for _ in range(N-1)]]
    # print(sep_boards)

    checks = [False]*(2*N)

    for x in range(N):
        for y in range(N):
            if input_board[x][y]:
                sep_boards[(x+y)%2][(x+y)//2].append([x,y])
    # for k in range(2):
    #     print(sep_boards[k])

    ans = 0
    global cnt, max_cnt
    for i in range(2):
        cnt, max_cnt = 0, 0
        btr(sep_boards[i], checks, N, len(sep_boards[i]), 0)
        ans += max_cnt

    print(ans)

solve()