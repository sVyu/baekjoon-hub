N = int(input())
ns = sorted(list(map(int, input().split())))

l, r = 0, N-1
cnt = 0

while l < r:
    cnt += 1
    if ns[l] > 0:
        ns[l] -= 1
        if ns[l] == 0:
            l += 1
    r -= 1

print(cnt)