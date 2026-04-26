import sys
input = sys.stdin.readline

N, M, Q = map(int, input().split())
board = [list(map(int, input().split())) for _ in range(N)]
new_board = [[0]*M for _ in range(N)]

for y in range(M):
    for x in range(N):
        new_board[x][y] = board[x][y] #
        if x >= 1:
            new_board[x][y] += new_board[x-1][y]

# for x in range(N):
#     print(new_board[x])

diag_board = [[0]*M for _ in range(N)]
for x_std in range(N):
    y = 0
    for x in range(x_std, N):
        diag_board[x][y] = new_board[x][y]
        if x > 0 and y > 0:
            diag_board[x][y] += diag_board[x-1][y-1]
        
        y += 1
        if y >= M: break

for y_std in range(M):
    x = 0
    for y in range(y_std, M):
        diag_board[x][y] = new_board[x][y]
        if x > 0 and y > 0:
            diag_board[x][y] += diag_board[x-1][y-1]

        x += 1
        if x >= N: break

# for x in range(N):
#     print(diag_board[x])

for _ in range(Q):
    x, y = map(int, input().split())
    print(diag_board[x-1][y-1])