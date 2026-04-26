import sys
input = sys.stdin.readline

def print_board(board, R):
    for x in range(R):
        print(*board[x], sep='')

def make_board(board, R, C):
    new_board = [['O']*C for _ in range(R)]
    bombs = [[x, y] for x in range(R) for y in range(C) if board[x][y] == 'O']
    # print(bombs)
    inc_xy = [[0, 1], [1, 0], [0, -1], [-1, 0]]

    for x, y in bombs:
        new_board[x][y] = '.'
        for px, py in inc_xy:
            nx, ny = x+px, y+py
            if 0 <= nx < R and 0 <= ny < C:
                new_board[nx][ny] = '.'
    return new_board

def solve():
    R, C, N = map(int, input().split())
    board = [list(input().rstrip()) for _ in range(R)]

    if (N-2)%2 == 0:
        print_board([['O']*C for _ in range(R)], R)
        return

    board_2sec = make_board(board, R, C)
    if (N-2)%4 == 3:
        if N == 1:
            print_board(board, R)
        else: # N >= 5
            # 1초 후랑 5초 후가 다른 경우가 있음
            board_5sec = make_board(board_2sec, R, C)
            print_board(board_5sec, R)
    else: #(N-2)%4 == 1:
        print_board(board_2sec, R)

solve()