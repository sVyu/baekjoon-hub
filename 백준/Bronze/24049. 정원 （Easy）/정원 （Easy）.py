N, M = map(int, input().split())

board = [[0]*(M+1) for _ in range(N+1)]
ns = list(map(int, input().split()))
ms = list(map(int, input().split()))

for i in range(N):
    board[1+i][0] = ns[i]
for i in range(M):
    board[0][1+i] = ms[i]

for x in range(1, N+1):
    for y in range(1, M+1):
        board[x][y] = board[x][y-1] ^ board[x-1][y]

print(board[N][M])