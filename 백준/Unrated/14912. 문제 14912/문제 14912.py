n, d = map(int, input().split())
ans = 0
for i in range(1, n+1):
    k = i
    while k > 0:
        if k % 10 == d:
            ans += 1
        k //= 10

print(ans)