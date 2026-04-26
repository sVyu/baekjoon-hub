import sys
input = sys.stdin.readline

N, M = map(int, input().split())
board = [[0]] + [[0]+list(map(int, input().split())) for _ in range(N)]
dp = [[int(1e11)]*(M+1) for _ in range(N+1)]
dp[0][1] = 0

for x in range(1, N+1):
    for y in range(1, M+1):
        dp[x][y] = min(dp[x-1][y], dp[x][y-1]) + board[x][y]

H = int(input())
print("YES", dp[N][M], sep='\n') if H >= dp[N][M] else print("NO")