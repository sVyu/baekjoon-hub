N = int(input())
boxes = list(map(int, input().split()))

dp = [0] * 1001
for box in boxes:
    dp[box] = dp[box-1]+1
    for idx in range(box, 1001):
        dp[idx] = max(dp[idx], dp[box])

print(dp[1000])