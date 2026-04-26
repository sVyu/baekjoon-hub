import sys
input = sys.stdin.readline

N = int(input())
lines = [list(map(int, input().split())) for _ in range(N)]
lines.sort(key=lambda x:(x[0]))
# print(lines)

limit = int(5e5)+1
# lcs
lcs = [lines[0]]
len_lcs = 1
# print(lcs)

dp = [0]*limit
dp[lines[0][0]] = 1

for i in range(1, N):
    if lcs[-1][1] < lines[i][1]:
        lcs.append(lines[i])
        len_lcs += 1
        target_idx = len_lcs-1
    else:
        l, r = 0, len_lcs-1
        target_idx = -1
        while l <= r:
            mid = (l+r)//2
            if lcs[mid][1] >= lines[i][1]:
                target_idx = mid
                r = mid-1
            else:
                l = mid+1

        lcs[target_idx] = lines[i]

    dp[lines[i][0]] = target_idx+1
# print(lcs)
# print(dp[:11])

target_val = max(dp)
targets = set()
for i in range(limit-1, -1, -1):
    if dp[i] == target_val:
        target_val -= 1
        targets.add(i)

ans = set(line[0] for line in lines) - targets
print(len(ans), *ans, sep='\n')