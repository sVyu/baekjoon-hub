N = int(input())
ns = [list(map(int, input().split())) for _ in range(N)]
ns.sort(key=lambda x:(x[0]))

max_sum = 0
ans = 0
for i in range(N):
    tmp_sum = 0
    for j in range(i, N):
        tmp_sum += max(0, ns[i][0] - ns[j][1])

    if max_sum < tmp_sum:
        max_sum = tmp_sum
        ans = ns[i][0]

print(ans)