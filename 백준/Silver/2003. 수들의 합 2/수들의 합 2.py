N, M = map(int, input().split())
ns = list(map(int, input().split()))

l, r = 0, 0
ans, sum_val = 0, ns[0]
while (l <= r) and (r <= N-1):
    # print(l, r)
    if sum_val == M:
        ans += 1
        sum_val -= ns[l]
        l += 1
        r += 1
        if r <= N-1:
            sum_val += ns[r]

    elif sum_val < M:
        r += 1
        if r <= N-1:
            sum_val += ns[r]

    else: # sum_val > M:
        if l < r:
            sum_val -= ns[l]
            l += 1
        else: # l == r
            sum_val -= ns[l]
            l += 1
            r += 1
            if r <= N-1:
                sum_val += ns[r]

print(ans)