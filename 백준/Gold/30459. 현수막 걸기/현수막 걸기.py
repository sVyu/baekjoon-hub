import sys
input = sys.stdin.readline

N, M, R = map(int, input().split())
ns = sorted(list(map(int, input().split())))
ms = list(map(int, input().split()))

ans = -1
for m in ms:
    l, r = 0, 1
    while l <= r:
        base = ns[r]-ns[l]
        s = base*m/2
        
        if s <= R:
            ans = max(ans, s)
            r += 1
            if r >= N:
                break
        else:
            l += 1

print('{:.1f}'.format(ans) if ans > 0 else -1)