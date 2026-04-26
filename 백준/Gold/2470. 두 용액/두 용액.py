N = int(input())
ns = sorted(list(map(int, input().split())))
# print(ns)

ans, min_val = [], int(2e9)+1
l, r = 0, N-1

while l < r:
    # print(l, r)
    this_val = ns[l]+ns[r]

    if abs(this_val) < min_val:
        ans = [l, r]
        min_val = abs(this_val)

    if this_val >= 0:
        r -= 1
    else:
        l += 1

print(ns[ans[0]], ns[ans[1]])