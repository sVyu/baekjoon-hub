N, K = map(int, input().split())
for _ in range(N):
    ns = list(map(int, input().split()))
    for _ in range(K):
        for n in ns:
            for _ in range(K):
                print(n, end=' ')
        print()