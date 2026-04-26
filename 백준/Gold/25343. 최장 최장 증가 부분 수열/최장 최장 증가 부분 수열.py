N = int(input())
board = [list(map(int, input().split())) for _ in range(N)]
dp = [[1]*N for _ in range(N)]

for x in range(N):
    for y in range(N):
        for i in range(x+1):
            for j in range(y+1):
                if board[i][j] < board[x][y]:
                    dp[x][y] = max(dp[x][y], dp[i][j]+1)

print(max(max(dp[x]) for x in range(N)))