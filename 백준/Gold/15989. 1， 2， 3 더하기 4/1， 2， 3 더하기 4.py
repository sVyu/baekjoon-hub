import sys
input = sys.stdin.readline

N = int(input())
dp = [[0, 0, 0] for _ in range(10001)]
dp[1] = [1, 0, 0]
dp[2] = [1, 1, 0]
dp[3] = [2, 0, 1]

for i in range(4, 10001):
    dp[i][0] = sum(dp[i-1])     # 1이 하나 이상 들어간 경우
    dp[i][1] = sum(dp[i-2][1:]) # 2나 3만 있는 경우
    dp[i][2] = dp[i-3][2]       # 3만 있는 경우

for _ in range(N):
    print(sum(dp[int(input())]))