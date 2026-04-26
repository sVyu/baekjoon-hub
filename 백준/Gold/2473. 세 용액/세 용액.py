N = int(input())
ns = sorted(list(map(int, input().split())))
# print(ns)
ans, closest_sum = [], int(3e9)+1

for mid in range(1, N-1):
    l, r = mid-1, mid+1
    while 0 <= l and r <= N-1:
        now_sum = ns[l]+ns[mid]+ns[r]
        # print(l, mid, r, closest_sum, now_sum)
        if closest_sum > abs(now_sum):
            closest_sum = abs(now_sum)
            ans = [ns[l], ns[mid], ns[r]]

        if now_sum >= 0:
            l -= 1
        else:
            r += 1

print(*ans)