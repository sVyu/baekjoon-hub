ss = list(input())
len_row = len(ss)*4+1
board = [['.']*len_row for _ in range(5)]

def rhombus(ky, s:str):
    for x in [0, 4]:
        board[x][ky+2] = s

    for x in [1, 3]:
        for y in [1, 3]:
            board[x][ky+y] = s

    for y in [0, 4]:
        board[2][ky+y] = s

for ky in range(0, len_row-1, 4):
    rhombus(ky, '#')

for ky in range(8, len_row-1, 12):
    rhombus(ky, '*')

for ky in range(2, len_row-1, 4):
    board[2][ky] = ss[ky//4]

for x in range(5):
    print(*board[x], sep='')