G = int(input())
l, r = 1, 1

ans = []
while l <= r:
    val = (r**2) - (l**2)
    if val < G:
        r += 1
        if r == 100000:
            break
    elif val > G:
        l += 1
    else:
        ans.append(r)
        l += 1
        r += 1
        if r == 100000:
            break

print(*ans, sep='\n') if ans else print(-1)