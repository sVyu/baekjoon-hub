import sys
input = sys.stdin.readline

N, M = map(int, input().split())
bs = sorted(list(map(int, input().split())))
bs.append(int(1e7))
# print(bs)
ps = [list(map(int, input().split())) for _ in range(M)]
ps = sorted(ps, key=lambda x:(x[0]))
# print(ps)

new_ps = [0]*M
for i in range(M):
    l, r = 0, N-1
    t = 0
    while l <= r:
        mid = (l+r)//2
        if bs[mid] <= ps[i][0]:
            t = mid
            l = mid+1
        else:
            r = mid-1
    # print(t)
    new_ps[i] = [min(abs(ps[i][0]-bs[t]), abs(bs[t+1]-ps[i][0])), ps[i][1]]
# print(new_ps)

P = 0
for d, w in new_ps:
    P = max(P, d*w)
print(P)