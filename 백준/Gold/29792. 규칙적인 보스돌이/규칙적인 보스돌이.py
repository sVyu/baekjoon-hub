import math

N, M, K = map(int, input().split())
ds = [int(input()) for _ in range(N)]
ps = [list(map(int, input().split())) for _ in range(K)]

ans = []
for d in ds:
    dp = [[0]*901 for _ in range(K+1)]

    for x in range(1, K+1):
        sec = math.ceil(ps[x-1][0]/d)
        # print(sec, ps[x][1])
        for y in range(1, 901):
            dp[x][y] = max(dp[x][y-1], dp[x-1][y])
            if y >= sec:
                dp[x][y] = max(dp[x][y], dp[x-1][y-sec]+ps[x-1][1])

    ans.append(max(dp[K]))

print(sum(sorted(ans)[-min(N,M):]))