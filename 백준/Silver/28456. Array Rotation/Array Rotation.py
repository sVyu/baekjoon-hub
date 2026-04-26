import sys
input = sys.stdin.readline

N = int(input())
board = [list(map(int, input().split())) for _ in range(N)]

for _ in range(int(input())):
    cmd = list(map(int, input().split()))
    if cmd[0] == 1:
        i = cmd[1]-1
        new_r = [board[i][N-1]]
        new_r.extend(board[i][:][:N-1])
        # print(new_r)
        board[i] = new_r
    else:
        new_board = [[0]*N for _ in range(N)]
        for i in range(N):
            for j in range(N):
                new_board[j][N-i-1] = board[i][j]
        board = new_board

for i in range(N):
    print(*board[i])