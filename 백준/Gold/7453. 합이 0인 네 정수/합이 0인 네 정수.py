import sys
input = sys.stdin.readline

n = int(input())
ns = [list(map(int, input().split())) for _ in range(n)]

ws, xs, ys, zs = [sorted([ns[i][k] for i in range(n)]) for k in range(4)]
# print(ws, xs, ys, zs)

js, ks = sorted([w+x for w in ws for x in xs]), sorted([y+z for y in ys for z in zs])
# print(js, ks)

l, len_js, r = 0, len(js), len(ks)-1

ans = 0
while l <= len_js-1 and r >= 0:
    s = js[l]+ks[r]
    if s < 0:
        l += 1
    elif s > 0:
        r -= 1
    else:
        l_cnt, r_cnt = 1, 1
        while l + l_cnt <= len_js-1 and js[l] == js[l+l_cnt]:
            l_cnt += 1

        while r - r_cnt >= 0 and ks[r] == ks[r-r_cnt]:
            r_cnt += 1

        l += l_cnt
        r -= r_cnt
        ans += (l_cnt * r_cnt)

print(ans)