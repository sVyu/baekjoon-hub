import math

n = int(input())

dp = [0] * (n+1)
square_nums = [0] + [0]*(int(math.sqrt(n)))

for i in range(1, n+1):
    dp[i] = i

for i in range(1, len(square_nums)):
    square_nums[i] = i**2
# print(dp)
# print(square_nums)

square_nums_i = 1
len_square_nums = len(square_nums)

for i in range(2, n+1):
    if square_nums_i < len_square_nums - 1 and\
        square_nums[square_nums_i+1] <= i:
        square_nums_i += 1
    
    for j in range(1, square_nums_i+1):
        dp[i] = min(dp[i], dp[i-square_nums[j]]+1)

print(dp[i])