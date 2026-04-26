N = int(input())
M = int(input())
ns = sorted(list(map(int, input().split())))

l, r = 0, N-1
ans = 0

while l < r :
    now_sum = ns[l]+ns[r]
    if now_sum == M:
        ans += 1
        l += 1
        r -= 1
    elif now_sum < M:
        l += 1
    else:
        r -= 1

print(ans)