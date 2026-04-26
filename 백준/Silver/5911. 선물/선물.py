N, B = map(int, input().split())
ns = [list(map(int, input().split())) for _ in range(N)]
ns.sort(key=lambda x:(x[0]+x[1], x[0]))
for i in range(N):
    ns[i].append(sum(ns[i]))
# print(ns)

ans = 0
for t in range(N):
    now, cnt = ns[t][0]//2 + ns[t][1], 1
    if now > B: continue
    ans = max(ans, 1)

    for i in range(N):
        if i != t:
            now += ns[i][2]
            cnt += 1

            if now <= B:
                ans = max(ans, cnt)
            else:
                break
print(ans)