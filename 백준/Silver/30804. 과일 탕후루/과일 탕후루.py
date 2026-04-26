N = int(input())
ns = list(map(int, input().split()))
cnts = [0]*10

l, r = 0, 0
cnts[ns[0]] += 1
kinds = 1

max_len = 1         # N >= 1
while l <= r:
    if kinds <= 2:
        r += 1
        if r >= N:
            break
        if cnts[ns[r]] == 0:
            kinds += 1

        cnts[ns[r]] += 1

    else:
        cnts[ns[l]] -= 1
        if cnts[ns[l]] == 0:
            kinds -= 1
        l += 1

    if kinds <= 2:
        max_len = max(max_len, r-l+1)

print(max_len)