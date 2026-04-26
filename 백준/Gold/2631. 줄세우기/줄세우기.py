N = int(input())
nums = [int(input()) for _ in range(N)]
dp = [1]*N

for i in range(1, N):
    for j in range(0, i):
        if nums[i] > nums[j] and dp[i] == dp[j]:
            dp[i] = dp[j]+1

print(N-max(dp))