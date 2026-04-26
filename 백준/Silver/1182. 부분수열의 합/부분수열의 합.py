import itertools
N, S = map(int, input().split())
n_list = list(map(int, input().split()))

ans = 0
for n in range(1, N+1):
    for i in itertools.combinations(n_list, n):
        if sum(i) == S:
            ans += 1

print(ans)