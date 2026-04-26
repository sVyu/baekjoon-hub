N = int(input())
board = [list(input().split()) for _ in range(N)]
# print(board)

for x in range(N):
    for y in range(N):
        if (x+y) % 2 == 0:
            board[x][y] = int(board[x][y])
# print(board)

global max_val, min_val
max_val, min_val = -3125, 3125
inc_xy = [[1, 0], [0, 1]]

def dfs(x, y, val, op):
    global max_val, min_val
    for px, py in inc_xy:
        nx, ny = x+px, y+py
        if 0 <= nx < N and 0 <= ny < N:
            next_val = val
            if (nx+ny) % 2:
                op = board[nx][ny]
            else:
                if op == '+':   next_val += board[nx][ny] 
                elif op == '-': next_val -= board[nx][ny]
                elif op == '*': next_val *= board[nx][ny] 

                if nx == N-1 and ny == N-1:
                    max_val = max(max_val, next_val)
                    min_val = min(min_val, next_val)
                    return
            dfs(nx, ny, next_val, op)

dfs(0, 0, board[0][0], '')

print(max_val, min_val)