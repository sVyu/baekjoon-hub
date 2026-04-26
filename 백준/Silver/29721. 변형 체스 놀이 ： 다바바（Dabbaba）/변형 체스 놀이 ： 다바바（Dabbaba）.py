N, K = map(int, input().split())
# xy = set()
ans_sets  = [set() for _ in range(N)]
dbb_sets = [set() for _ in range(N)]

dbb = ['']*K
for i in range(K):
    x, y = map(int, input().split())
    dbb[i] = [x-1, y-1]
    dbb_sets[x-1].add(y-1)
# print(dbb)

inc_xy = [[0, 1], [1, 0], [0, -1], [-1, 0]]
for x, y in dbb:
    for px, py in inc_xy:
        nx, ny = x+2*px, y+2*py
        if 0 <= nx < N and 0 <= ny < N:
            if ny not in dbb_sets[nx]:
                ans_sets[nx].add(ny)

# for i in range(N):
#     print(i, ans_sets[i])

print(sum(len(ans_sets[i]) for i in range(N)))