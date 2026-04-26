N = int(input())
M = int(input())
m_set = set({int(input()) for _ in range(M)})
dp = [[0]*2 for _ in range(N+1)]
dp[0] = [1, 0]
dp[1] = [1, 0]
# print(m_set)

ans = 1
for x in range(1, N+1):
    if x in m_set:
        ans *= sum(dp[x-1])
        dp[x-1] = [0, 0]
        dp[x] = [1, 0]
        # dp[x+1]이 있을 경우, [1, 0] 값이 됨
    else:
        # [x][0] 은 이 자리를 x가 그대로 차지하는 경우
        # [x][1] 은 [x-1] 자리의 값과 cross 하는 경우
        dp[x][0] = sum(dp[x-1])
        if x >= 2:
            dp[x][1] = sum(dp[x-2])

ans *= sum(dp[N])
print(ans)