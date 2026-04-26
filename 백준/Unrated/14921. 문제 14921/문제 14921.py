N = int(input())
ns = list(map(int, input().split()))

l, r = 0, N-1
val = int(2e8)+1

while l < r:
    now = ns[l]+ns[r]
    if abs(val) > abs(now):
        val = now

    if now < 0: l += 1
    else: r -= 1

print(val)