N = int(input())
board = [list(map(int, input().split())) for _ in range(N)]
sums = [[0]*N for _ in range(N)]

# prefix sum
for x in range(N):
    for y in range(N):
        if x == 0:
            sums[x][y] = board[x][y]
        else:
            sums[x][y] = sums[x-1][y]+board[x][y]

for y in range(1, N):
    for x in range(N):
        sums[x][y] = sums[x][y-1]+sums[x][y]

# nb : new_board
nb = [[0]*(N+1) for _ in range(N+1)]
for x in range(N):
    for y in range(N):
        nb[x+1][y+1] = sums[x][y]

ans = -int(9e7)
for k in range(1, N+1):
    for x in range(N+1-k):
        for y in range(N+1-k):
            ans = max(ans, nb[x+k][y+k]-nb[x+k][y]-nb[x][y+k]+nb[x][y])

print(ans)