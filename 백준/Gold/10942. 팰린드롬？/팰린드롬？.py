import sys
input = sys.stdin.readline

def palindrome_check(N, ns, dp, l, r):
    while 0 <= l and r <= N-1:
        if ns[l] == ns[r]:
            dp[l][r] = 1
            l -= 1
            r += 1
        else:
            break

def solve():
    N = int(input())
    ns = list(map(int, input().split()))

    dp = [[0]*N for _ in range(N)]
    for i in range(N):
        palindrome_check(N, ns, dp, i, i)
        palindrome_check(N, ns, dp, i, i+1)

    # for x in range(N):
    #     print(dp[x])

    for _ in range(int(input())):
        S, E = map(int, input().split())
        print(dp[S-1][E-1])

solve()