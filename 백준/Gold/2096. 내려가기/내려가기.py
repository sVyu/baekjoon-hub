import sys
input = sys.stdin.readline

N = int(input())
max_dp, min_dp = [0]*3, [0]*3

for _ in range(N):
    scores = list(map(int, input().split()))
    new_max_dp, new_min_dp = [0]*3, [0]*3

    new_max_dp[0] = scores[0] + max(max_dp[0], max_dp[1])
    new_min_dp[0] = scores[0] + min(min_dp[0], min_dp[1])

    new_max_dp[1] = scores[1] + max(max_dp[0], max_dp[1], max_dp[2])
    new_min_dp[1] = scores[1] + min(min_dp[0], min_dp[1], min_dp[2])
    
    new_max_dp[2] = scores[2] + max(max_dp[1], max_dp[2])
    new_min_dp[2] = scores[2] + min(min_dp[1], min_dp[2])

    max_dp, min_dp = new_max_dp, new_min_dp

print(max(max_dp), min(min_dp))