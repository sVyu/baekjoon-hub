import sys
input = sys.stdin.readline

def solve():
    N, M, K = map(int, input().split())
    ns = list(map(int, input().split()))
    ks = list(map(int, input().split())) + [N+1]

    sums = [0]*(N+1)
    for i in range(1, N+1):
        sums[i] = sums[i-1]+ns[i-1]

    ans = sorted([[sums[ks[k+1]-1]-sums[ks[k]-1], ks[k]] for k in range(K)], key=lambda x:(-x[0], x[1]))[:M]
    print(*sorted([a[1] for a in ans]), sep='\n')

solve()