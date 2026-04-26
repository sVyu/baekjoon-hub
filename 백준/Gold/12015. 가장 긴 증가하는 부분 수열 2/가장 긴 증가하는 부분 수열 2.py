import sys
input = sys.stdin.readline

N = int(input())
ns = list(map(int, input().split()))

dp = [0]*N
values, level = [-1]*N, 0
values[0] = ns[0]
# print(values)

for i in range(1, N):
    if values[level] < ns[i]:
        level += 1
        dp[i] = level
        values[level] = ns[i]
        continue

    target_idx = -1
    # bot, top → idx 접근
    bot, top = 0, level
    while bot <= top:
        mid = (bot+top)//2

        if values[mid] < ns[i]:
            bot = mid+1
        else: # values[mid] >= ns[i]:
            top = mid-1
            target_idx = mid

    values[target_idx] = ns[i]
    dp[i] = target_idx
    # print(i, target_idx, dp, values)

# print(dp)
# print(values)
print(max(dp)+1)