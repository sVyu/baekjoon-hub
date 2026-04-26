import sys
input = sys.stdin.readline

N, Q = map(int, input().split())
s, now, e = -1, -1, -1
pgs = []

for _ in range(Q):
    cmds = list(input().split())
    # print(cmds)

    if cmds[0] == "B":
        if s < now:
            now -= 1
    elif cmds[0] == "F":
        if now < e:
            now += 1
    elif cmds[0] == "A":
        n = int(cmds[1])
        if now == -1:
            s, now, e = 0, 0, 0
            pgs = [n]
        else:
            for _ in range(e-now):
                pgs.pop()
            pgs.append(n)
            now += 1
            e = now
    else:
        if now != -1:
            tmp_pgs = []
            prev = -1

            for p in pgs[:now]:
                if prev != p:
                    tmp_pgs.append(p)
                prev = p

            gap = now-len(tmp_pgs)
            tmp_pgs.extend(pgs[now:])
            pgs = tmp_pgs

            now -= gap
            e -= gap

# print(s, now, e)
# print(pgs)

print(pgs[now])
print(*pgs[:now][::-1]) if s < now else print(-1)
print(*pgs[(now+1):]) if now < e else print(-1)