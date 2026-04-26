n, k = map(int, input().split())
nums = [int(input()) for _ in range(n)]
dp = [0] + [-1]*k

for num in nums:
    for idx in range(num, k+1):
        if dp[idx-num] != -1:
            if dp[idx] == -1:
                dp[idx] = dp[idx-num]+1
            else:
                dp[idx] = min(dp[idx], dp[idx-num]+1)
print(dp[k])