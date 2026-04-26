import sys
input = sys.stdin.readline

N = int(input())
ns = [list(map(int, input().split())) for _ in range(N)]
ns.sort(key=lambda x:x[0])

# LIS
dp = [0]*N
for x in range(1, N):
    for y in range(x):
        if dp[x] == dp[y] and ns[x][1] > ns[y][1]:
            dp[x] += 1

print(N-max(dp)-1)