N, M = map(int, input().split())
limits = [0] + list(map(int, input().split()))
ans = [[] for _ in range(N+1)]

for _ in range(2):
    tmps = [[] for _ in range(M+1)]
    for i in range(N):
        ns = list(map(int, input().split()))
        for n in ns[:-1]:
            tmps[n].append(i+1)

    for i in range(1, M+1):
        len_tmps_i = len(tmps[i])
        if limits[i] >= len_tmps_i:
            for k in tmps[i]:
                ans[k].append(i)
        limits[i] -= len_tmps_i

for i in range(1, N+1):
    print(*sorted(ans[i])) if ans[i] else print('망했어요')