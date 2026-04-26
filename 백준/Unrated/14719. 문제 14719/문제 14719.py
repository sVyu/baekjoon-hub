H, W = map(int, input().split())
ns = list(map(int, input().split()))

# std : standard, mhi : max_height_index
ans, std = 0, 0
mhi = ns.index(max(ns))

def cal_s(s, e, delta):
    global ans
    mhi_yet = s
    for i in range(s+delta, e+delta, delta):
        if ns[mhi_yet] <= ns[i]:
            for j in range(mhi_yet, i, delta):
                ans += ns[mhi_yet] - ns[j]
            mhi_yet = i

cal_s(0, mhi, 1)
cal_s(W-1, mhi, -1)
print(ans)