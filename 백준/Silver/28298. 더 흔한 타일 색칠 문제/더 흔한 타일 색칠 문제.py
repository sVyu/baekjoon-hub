N, M, K = map(int, input().split())
board = [list(input()) for _ in range(N)]
cnts = [[[0]*26 for _ in range(K)] for _ in range(K)]

for x in range(N):
    for y in range(M):
        cnts[x%K][y%K][ord(board[x][y])-65] += 1
# print(cnts)

ans = 0
repeat = N*M//K
for x in range(K):
    for y in range(K):
        max_cnt, alpha = 0, ''
        for i in range(26):
            if max_cnt < cnts[x][y][i]:
                max_cnt = cnts[x][y][i]
                alpha = i
        new_alpha = chr(alpha+65)
        if board[x][y] != new_alpha:
            board[x][y] = new_alpha
            ans += 1

for i in range(N//K):
    for j in range(M//K):
        for x in range(K):
            for y in range(K):
                if board[x+i*K][y+j*K] != board[x][y]:
                    board[x+i*K][y+j*K] = board[x][y]
                    ans += 1

print(ans)
for x in range(N):
    print(*board[x], sep='')