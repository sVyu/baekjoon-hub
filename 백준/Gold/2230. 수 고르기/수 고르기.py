N, M = map(int, input().split())
ns = sorted([int(input()) for _ in range(N)])

l, r = 0, 0
ans = int(2e9)

while l <= r and r <= N-1:
    gap = ns[r]-ns[l]
    if gap < M:
        r += 1
    elif gap > M:
        ans = min(ans, gap)
        l += 1
    else:
        ans = M
        break

print(ans)