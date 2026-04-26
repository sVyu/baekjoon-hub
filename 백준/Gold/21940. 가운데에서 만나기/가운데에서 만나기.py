import sys
input = sys.stdin.readline

N, M = map(int, input().split())
INF = int(4e10)+1
board = [[INF]*(N+1) for _ in range(N+1)]

for _ in range(M):
    a, b, t = map(int, input().split())
    board[a][b] = min(board[a][b], t)

for x in range(1, N+1):
    board[x][x] = 0

for k in range(1, N+1):
    for a in range(1, N+1):
        for b in range(1, N+1):
            board[a][b] = min(board[a][b], board[a][k]+board[k][b])

# for x in range(N+1):
#     print(board[x])

K = int(input())
cs = list(map(int, input().split()))

ans_d = INF
ans_vs = []
for v in range(1, N+1):
    tmp_d = 0
    for c in cs:
        tmp_d = max(tmp_d, board[c][v]+board[v][c])

    if ans_d > tmp_d:
        ans_d = tmp_d
        ans_vs = [v]
    elif ans_d == tmp_d:
        ans_vs.append(v)

# print(ans_d)
print(*ans_vs)