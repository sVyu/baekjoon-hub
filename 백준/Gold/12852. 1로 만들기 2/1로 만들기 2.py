def btr(dp, n, ans):
    if n > 1:
        if n % 2 == 0 and dp[n//2] == dp[n]-1: btr(dp, n//2, ans)
        elif n % 3 == 0 and dp[n//3] == dp[n]-1: btr(dp, n//3, ans)
        else: btr(dp, n-1, ans)

    ans.append(n)
    return ans

def solve():
    N = int(input())
    INF = int(1e6)+1

    dp = [INF]*(N+1)
    dp[1] = 0
    for i in range(2, N+1):
        dp[i] = dp[i-1]+1
        if i % 2 == 0: dp[i] = min(dp[i], dp[i//2]+1)
        if i % 3 == 0: dp[i] = min(dp[i], dp[i//3]+1)
    # print(dp)

    print(dp[N])
    print(*btr(dp, N, [])[::-1])

solve()