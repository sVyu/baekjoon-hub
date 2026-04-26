board = [list(input()) for _ in range(8)]
w, b = 0, 0

for x in range(8):
    for y in range(8):
        if board[x][y] == 'P': w += 1
        elif board[x][y] == 'N': w += 3
        elif board[x][y] == 'B': w += 3
        elif board[x][y] == 'R': w += 5
        elif board[x][y] == 'Q': w += 9

        elif board[x][y] == 'p': b += 1
        elif board[x][y] == 'n': b += 3
        elif board[x][y] == 'b': b += 3
        elif board[x][y] == 'r': b += 5
        elif board[x][y] == 'q': b += 9

print(w-b)