import sys
input = sys.stdin.readline

N, K, T = map(int, input().split())
ns = sorted(list(map(int, input().split())))

l, r = 0, N-1
ans = True

while l < r:
    while l < N and ns[l] == 0:
        l += 1

    if l >= r:
        break

    gab = K - ns[r]
    if gab > T : break # 불가능

    if gab > ns[l]:
        T -= ns[l]
        ns[r] += ns[l]
        ns[l] = 0
        l += 1

    else: # gab <= ns[l]
        T -= gab
        ns[r] = K
        ns[l] -= gab
        r -= 1

pos = True
for i in range(l, r+1):
    if ns[i] not in [0, K]:
        pos = False
        break

print("YES" if pos else "NO")