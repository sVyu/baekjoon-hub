def solve():
    N, M = map(int, input().split())
    ns = [i for i in range(N+1)]

    for _ in range(M):
        l, r = map(int, input().split())
        while l <= r:
            ns[l], ns[r] = ns[r], ns[l]
            l += 1
            r -= 1

    print(*ns[1:])

solve()