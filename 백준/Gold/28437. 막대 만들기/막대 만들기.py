import sys
input = sys.stdin.readline

N = int(input())
ns = list(map(int, input().split()))
Q = int(input())
qs = list(map(int, input().split()))

limit = int(1e5)
dp = [0]*(limit+1)
for n in ns:
    dp[n] += 1
for i in range(1, limit+1):
    for a in range(2, limit+1):
        if i*a <= limit:
            dp[i*a] += dp[i]
        else:
            break

for q in qs:
    print(dp[q], end=' ')