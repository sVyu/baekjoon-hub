s = list(input())
# print(s)

len_s = len(s)
dp1 = [[0] * len_s for _ in range(len_s)]
dp2 = [[0] * len_s for _ in range(len_s)]

for i in range(len_s):
    for k in range(min(i, len_s - 1 - i) + 1):
        if s[i - k] == s[i + k]:
            dp1[i][i - k] = 2 * k + 1
        else:
            break

for i in range(len_s - 1):
    for k in range(min(i, len_s - 2 - i) + 1):
        if s[i - k] == s[i + k + 1]:
            dp2[i][i - k] = 2 * (k + 1)
        else:
            break

# for i in range(len_s):
#     print(dp1[i])
#     # print(dp2[i])
# print()

dp3 = [2500] * (len_s + 1)
dp3[0] = 0

for y in range(len_s):
    for x in range(len_s):
        for this_dp in [dp1, dp2]:
            if this_dp[x][y] == 0:
                continue

            ny = y + this_dp[x][y]
            dp3[ny] = min(dp3[ny], dp3[y] + 1)

print(dp3[len_s])