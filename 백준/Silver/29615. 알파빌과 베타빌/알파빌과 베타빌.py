N, M = map(int, input().split())
ns = list(map(int, input().split()))
ms = set(map(int, input().split()))
# print(ms)

l, r = 0, N-1
cnt = 0

while l < r:
    while l < r and ns[l] in ms:
        l += 1
    
    while l < r and ns[r] not in ms:
        r -= 1

    if l < r:
        cnt += 1
        ns[l], ns[r] = ns[r], ns[l]

    l += 1
    r -= 1

print(cnt)