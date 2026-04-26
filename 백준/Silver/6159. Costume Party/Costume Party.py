N, S = map(int, input().split())
ns = sorted([int(input()) for _ in range(N)])

l, r = 0, N-1
ans = 0

while l < r:
    if (ns[l]+ns[r]) <= S:
        ans += r-l
        l += 1
    else:
        r -= 1

print(ans)
