import sys
input = sys.stdin.readline

N = int(input())
ns = [list(map(int, input().split())) for _ in range(N)]
ns = [ns[i][0] for i in range(N)] + [ns[-1][1]]
# print(ns)

INF = int(2**31)-1
dp = [[INF]*(N+2) for _ in range(N+2)]

for x in range(N+2):
    if x-1 >= 0:
        dp[x][x-1] = 0
    dp[x][x] = 0
    if x+1 < (N+2):
        dp[x][x+1] = 0

# # 전체 숫자 : N+1개
for w in range(3, N+2):
    for s in range(0, N+2-w):
        # print(w, s)
        for i in range(1, w-1):
            dp[s][s+w-1] = min(dp[s][s+w-1], dp[s][s+i]+dp[s+i][s+w-1]+(ns[s]*ns[s+i]*ns[s+w-1]))

print(dp[0][N])