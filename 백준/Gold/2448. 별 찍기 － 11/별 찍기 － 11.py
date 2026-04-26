def recursion(board, N, x, y, d):
    if d != 3:
        half_d = d//2
        recursion(board, N, x, y, half_d)
        recursion(board, N, x + half_d, y, half_d)
        recursion(board, N, x + half_d, y+(2*half_d), half_d)
    else:
        board[x][y] = '*'
        board[x+1][y] = '*'
        board[x+1][y+1] = ' '
        board[x+1][y+2] = '*'
        # board[x+2][y:y+6] = '*'*5
        for i in range(5):
            board[x+2][y+i] = '*'

def solve():
    N = int(input()) # N은 항상 3×2k 수
    board = [[' ']*(6*(N//3)) for _ in range(N)]

    recursion(board, N, 0, 0, N)

    # 출력용
    for x in range(N):
        print(' '*(N-1-x), end='')
        for y in range((2*x)+1):
            print(board[x][y], end='')
        print(' '*(N-1-x), end='') # 이거 때문인가
        print()
    
    # 확인용
    # print(*board[N-1], sep='')

solve()