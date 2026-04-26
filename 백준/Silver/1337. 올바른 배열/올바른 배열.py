N = int(input())
ns = sorted([int(input()) for _ in range(N)])

ans = 4
r = 0
for l in range(N):
    while r < N-1:
        r += 1
        if (ns[r] - ns[l]) >= 5:
            r -= 1
            break
    ans = min(ans, 4-r+l)

print(ans)