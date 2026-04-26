import sys
input = sys.stdin.readline

limit = int(1e6)
dp = [1]*(limit+1)
for i in range(1, 1001):
    dp[i**2] = 0

for i in range(1, limit+1):
    if dp[i] == 1:
        for j in range(1, limit+1):
            v = j**2
            if limit < (i+v): break
            dp[i+v] = 0

for _ in range(int(input())):
    print('koosaga' if dp[int(input())] == 0 else 'cubelover')