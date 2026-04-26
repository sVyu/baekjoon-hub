import itertools

def solve():
    N, L, R, X = map(int, input().split())
    ns = list(map(int, input().split()))

    ans = 0
    for k in range(1, N+1):
        for idxs in itertools.combinations([i for i in range(N)], k):
            tns = [ns[i] for i in idxs]
            # print(this_ns)

            if (L <= sum(tns) <= R) and (max(tns) - min(tns) >= X):
                ans += 1

    print(ans)

solve()