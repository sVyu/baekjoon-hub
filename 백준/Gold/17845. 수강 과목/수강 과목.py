import sys
input = sys.stdin.readline

N, K = map(int, input().split())
dp = [0]*(N+1)

for _ in range(K):
    importance, needed_time = map(int, input().split())
    for y in range(N, needed_time-1, -1):
        dp[y] = max(dp[y], dp[y-needed_time]+importance)

print(dp[N])