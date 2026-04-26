str1 = list(input())
str2 = list(input())

x, y = len(str1), len(str2)
dp = [0] * y

for kx in range(x):
    cnt = 0
    for ky in range(y):
        if cnt < dp[ky]:
            cnt = dp[ky]
        elif str1[kx] == str2[ky]:
            dp[ky] = cnt+1
    # print(dp)

print(max(dp))