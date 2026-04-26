x, y = map(int, input().split())
k = x+y

now = 0
tmp = 1
# 이분탐색 가능
while now < k:
    now += tmp
    tmp += 1
tmp -= 1

ans = 0
if now == k:
    while x > 0:
        if x > tmp:
            while x > tmp :
                x -= tmp
                ans += 1
                tmp -= 1
        else:
            ans += 1
            break
    print(ans)
else:
    print(-1)