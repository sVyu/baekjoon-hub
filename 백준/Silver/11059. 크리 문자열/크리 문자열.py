def solve():
    ns = [0]+list(map(int, input()))
    N = len(ns)
    sums = [0]*N

    for i in range(1, N):
        sums[i] = sums[i-1]+ns[i]
    # print(sums)

    ans = 0
    for i in range(N-1):
        for k in range((N-1-i)//2, 0, -1):
            if (sums[i+k]-sums[i]) == (sums[i+2*k]-sums[i+k]):
                ans = max(ans, 2*k)
    print(ans)

solve()