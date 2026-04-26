dp = dict()
dp[0] = 1

def rec(N, P, Q, X, Y):
    if N <= 0: return 1

    # lto : less_than_one
    lto = [False, False]
    ns = [(N//P)-X, (N//Q)-Y]

    for i in range(2):
        if ns[i] <= 0: lto[i] = True
        elif ns[i] not in dp:
            dp[ns[i]] = rec(ns[i], P, Q, X, Y)

    return (1 if lto[0] else dp[(N//P)-X]) + (1 if lto[1] else dp[(N//Q)-Y])

def solve():
    N, P, Q, X, Y = map(int, input().split())
    print(rec(N, P, Q, X, Y))

solve()
